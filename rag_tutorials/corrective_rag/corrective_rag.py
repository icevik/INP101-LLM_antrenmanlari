from langchain import hub
from langchain.output_parsers import PydanticOutputParser
from langchain_core.output_parsers import StrOutputParser
from langchain.schema import Document
from pydantic import BaseModel, Field
import streamlit as st
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from langchain_community.tools import TavilySearchResults
from langchain_community.vectorstores import Qdrant
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.messages import HumanMessage        
from langgraph.graph import END, StateGraph
from typing import Dict, TypedDict
from langchain_core.prompts import PromptTemplate
import pprint
import yaml
import nest_asyncio
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
import tempfile
import os
from langchain_anthropic import ChatAnthropic
from tenacity import retry, stop_after_attempt, wait_exponential


nest_asyncio.apply()

retriever = None

def initialize_session_state():
    """Oturum durumu değişkenlerini API anahtarları ve URL'ler için başlatır."""
    if 'initialized' not in st.session_state:
        st.session_state.initialized = False
        # API anahtarlarını ve URL'leri başlat
        st.session_state.anthropic_api_key = ""
        st.session_state.openai_api_key = ""
        st.session_state.tavily_api_key = ""
        st.session_state.qdrant_api_key = ""
        st.session_state.qdrant_url = "http://localhost:6333"
        st.session_state.doc_url = "https://arxiv.org/pdf/2307.09288.pdf"  
        
def setup_sidebar():
    """API anahtarları ve yapılandırma için kenar çubuğunu ayarlar."""
    with st.sidebar:
        st.subheader("API Yapılandırması")
        st.session_state.anthropic_api_key = st.text_input("Anthropic API Anahtarı", value=st.session_state.anthropic_api_key, type="password", help="Claude 3 modeli için gerekli")
        st.session_state.openai_api_key = st.text_input("OpenAI API Anahtarı", value=st.session_state.openai_api_key, type="password")
        st.session_state.tavily_api_key = st.text_input("Tavily API Anahtarı", value=st.session_state.tavily_api_key, type="password")
        st.session_state.qdrant_url = st.text_input("Qdrant URL", value=st.session_state.qdrant_url)
        st.session_state.qdrant_api_key = st.text_input("Qdrant API Anahtarı", value=st.session_state.qdrant_api_key, type="password")
        st.session_state.doc_url = st.text_input("Belge URL", value=st.session_state.doc_url)
        
        if not all([st.session_state.openai_api_key, st.session_state.anthropic_api_key, st.session_state.qdrant_url]):
            st.warning("Lütfen gerekli API anahtarlarını ve URL'leri sağlayın")
            st.stop()
        
        st.session_state.initialized = True

initialize_session_state()
setup_sidebar()

# Oturum durumu değişkenlerini kullan
openai_api_key = st.session_state.openai_api_key
tavily_api_key = st.session_state.tavily_api_key
anthropic_api_key = st.session_state.anthropic_api_key

# Embeddings başlatma
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=st.session_state.openai_api_key
)

# Qdrant istemcisini başlat
client = QdrantClient(
    url=st.session_state.qdrant_url,
    api_key=st.session_state.qdrant_api_key
)

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
def execute_tavily_search(tool, query):
    return tool.invoke({"query": query})

def web_search(state):
    """Tavily API kullanarak yeniden ifade edilen soruya göre web araması yapar."""
    print("~-web araması-~")
    state_dict = state["keys"]
    question = state_dict["question"]
    documents = state_dict["documents"]
    
    # İlerleme yer tutucusu oluştur
    progress_placeholder = st.empty()
    progress_placeholder.info("Web araması başlatılıyor...")
    
    try:
        # Tavily API anahtarını doğrula
        if not st.session_state.tavily_api_key:
            progress_placeholder.warning("Tavily API anahtarı sağlanmadı - web araması atlanıyor")
            return {"keys": {"documents": documents, "question": question}}
        
        progress_placeholder.info("Arama aracı yapılandırılıyor...")
        
        # Tavily arama aracını başlat
        tool = TavilySearchResults(
            api_key=st.session_state.tavily_api_key,
            max_results=3,
            search_depth="advanced"
        )
        
        # Yeniden deneme mantığı ile aramayı gerçekleştir
        progress_placeholder.info("Arama sorgusu yürütülüyor...")
        try:
            search_results = execute_tavily_search(tool, question)
        except Exception as search_error:
            progress_placeholder.error(f"Yeniden denemelerden sonra arama başarısız oldu: {str(search_error)}")
            return {"keys": {"documents": documents, "question": question}}
        
        if not search_results:
            progress_placeholder.warning("Arama sonucu bulunamadı")
            return {"keys": {"documents": documents, "question": question}}
        
        # Sonuçları işle
        progress_placeholder.info("Arama sonuçları işleniyor...")
        web_results = []
        for result in search_results:
            # İlgili bilgileri çıkar ve biçimlendir
            content = (
                f"Başlık: {result.get('title', 'Başlık yok')}\n"
                f"İçerik: {result.get('content', 'İçerik yok')}\n"
            )
            web_results.append(content)
        
        # Sonuçlardan belge oluştur
        web_document = Document(
            page_content="\n\n".join(web_results),
            metadata={
                "source": "tavily_search",
                "query": question,
                "result_count": len(web_results)
            }
        )
        documents.append(web_document)
        
        progress_placeholder.success(f"{len(web_results)} arama sonucu başarıyla eklendi")
        
    except Exception as error:
        error_msg = f"Web araması hatası: {str(error)}"
        print(error_msg)
        progress_placeholder.error(error_msg)
    finally:
        progress_placeholder.empty()
    return {"keys": {"documents": documents, "question": question}}


def load_documents(file_or_url: str, is_url: bool = True) -> list:
    try:
        if is_url:
            loader = WebBaseLoader(file_or_url)
            loader.requests_per_second = 1
        else:
            file_extension = os.path.splitext(file_or_url)[1].lower()
            if file_extension == '.pdf':
                loader = PyPDFLoader(file_or_url)
            elif file_extension in ['.txt', '.md']:
                loader = TextLoader(file_or_url)
            else:
                raise ValueError(f"Desteklenmeyen dosya türü: {file_extension}")
        
        return loader.load()
    except Exception as e:
        st.error(f"Belge yükleme hatası: {str(e)}")
        return []

st.subheader("Belge Girişi")
input_option = st.radio("Giriş yöntemini seçin:", ["URL", "Dosya Yükleme"])

docs = None  

if input_option == "URL":
    url = st.text_input("Belge URL'sini girin:", value=st.session_state.doc_url)
    if url:
        docs = load_documents(url, is_url=True)
else:
    uploaded_file = st.file_uploader("Bir belge yükleyin", type=['pdf', 'txt', 'md'])
    if uploaded_file:
        # Yüklemeyi saklamak için geçici bir dosya oluştur
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            docs = load_documents(tmp_file.name, is_url=False)
        # Geçici dosyayı temizle
        os.unlink(tmp_file.name)

if docs:
    text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=500, chunk_overlap=100
    )
    all_splits = text_splitter.split_documents(docs)

    client = QdrantClient(url=st.session_state.qdrant_url, api_key=st.session_state.qdrant_api_key)
    collection_name = "rag-qdrant"

    try:
        # Koleksiyon varsa silmeyi dene
        client.delete_collection(collection_name)
    except Exception:
        pass  

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
    )

    # Vektör deposu oluştur
    vectorstore = Qdrant(
        client=client,
        collection_name=collection_name,
        embeddings=embeddings,
    )

    # Belgeleri vektör deposuna ekle
    vectorstore.add_documents(all_splits)
    retriever = vectorstore.as_retriever()


class GraphState(TypedDict):
    keys: Dict[str, any]


def retrieve(state):
    print("~-al-~")
    state_dict = state["keys"]
    question = state_dict["question"]
    
    if retriever is None:
        return {"keys": {"documents": [], "question": question}}
        
    documents = retriever.get_relevant_documents(question)
    return {"keys": {"documents": documents, "question": question}}


def generate(state):
    """Claude 3 modeli kullanarak cevap oluşturur"""
    print("~-oluştur-~")
    state_dict = state["keys"]
    question, documents = state_dict["question"], state_dict["documents"]
    try:
        prompt = PromptTemplate(template="""Aşağıdaki bağlama göre, lütfen soruyu yanıtlayın.
            Bağlam: {context}
            Soru: {question}
            Cevap:""", input_variables=["context", "question"])
        llm = ChatAnthropic(model="claude-3-5-sonnet-20241022", api_key=st.session_state.anthropic_api_key,
                           temperature=0, max_tokens=1000)
        context = "\n\n".join(doc.page_content for doc in documents)

        # Zincir oluştur ve çalıştır
        rag_chain = (
            {"context": lambda x: context, "question": lambda x: question} 
            | prompt 
            | llm 
            | StrOutputParser()
        )

        generation = rag_chain.invoke({})

        return {
            "keys": {
                "documents": documents,
                "question": question,
                "generation": generation
            }
        }

    except Exception as e:
        error_msg = f"Oluşturma işlevinde hata: {str(e)}"
        print(error_msg)
        st.error(error_msg)
        return {"keys": {"documents": documents, "question": question, 
                "generation": "Üzgünüm, yanıt oluştururken bir hata oluştu."}}

def grade_documents(state):
    """Alınan belgelerin ilgili olup olmadığını belirler."""
    print("~-ilgililiği kontrol et-~")
    state_dict = state["keys"]
    question = state_dict["question"]
    documents = state_dict["documents"]

    llm = ChatAnthropic(model="claude-3-5-sonnet-20241022", api_key=st.session_state.anthropic_api_key,
                       temperature=0, max_tokens=1000)

    prompt = PromptTemplate(template="""Bir kullanıcı sorusuna göre alınan bir belgenin ilgililiğini değerlendiriyorsunuz.
        SADECE "score" alanı "yes" veya "no" olan bir JSON nesnesi döndürün.
        Başka metin veya açıklama eklemeyin.
        
        Belge: {context}
        Soru: {question}
        
        Kurallar:
        - İlgili anahtar kelimeleri veya anlamsal anlamı kontrol edin
        - Sadece açık uyumsuzlukları filtrelemek için esnek değerlendirme kullanın
        - Tam olarak bu örnek gibi döndürün: {{"score": "yes"}} veya {{"score": "no"}}""",
        input_variables=["context", "question"])

    chain = (
        prompt 
        | llm 
        | StrOutputParser()
    )

    filtered_docs = []
    search = "No"
    
    for d in documents:
        try:
            response = chain.invoke({"question": question, "context": d.page_content})
            import re
            json_match = re.search(r'\{.*\}', response)
            if json_match:
                response = json_match.group()
            
            import json
            score = json.loads(response)
            
            if score.get("score") == "yes":
                print("~-değerlendirme: belge ilgili-~")
                filtered_docs.append(d)
            else:
                print("~-değerlendirme: belge ilgili değil-~")
                search = "Yes"
                
        except Exception as e:
            print(f"Belge değerlendirme hatası: {str(e)}")
            # Hata durumunda, güvenli olmak için belgeyi tut
            filtered_docs.append(d)
            continue

    return {"keys": {"documents": filtered_docs, "question": question, "run_web_search": search}}


def transform_query(state):
    """Daha iyi bir soru üretmek için sorguyu dönüştürür."""
    print("~-sorguyu dönüştür-~")
    state_dict = state["keys"]
    question = state_dict["question"]
    documents = state_dict["documents"]

    # Bir prompt şablonu oluştur
    prompt = PromptTemplate(
        template="""Bu sorunun çekirdek anlamsal anlamını ve amacını analiz ederek 
        arama için optimize edilmiş bir versiyonunu oluşturun.
        \n ------- \n
        {question}
        \n ------- \n
        Sadece geliştirilmiş soruyu döndürün, başka metin eklemeyin:""",
        input_variables=["question"],
    )

    # Gemini yerine Claude kullan
    llm = ChatAnthropic(
        model="claude-3-5-sonnet-20240620",
        anthropic_api_key=st.session_state.anthropic_api_key,
        temperature=0,
        max_tokens=1000
    )

    # Prompt
    chain = prompt | llm | StrOutputParser()
    better_question = chain.invoke({"question": question})

    return {
        "keys": {"documents": documents, "question": better_question}
    }


def decide_to_generate(state):
    print("~-oluşturmaya karar ver-~")
    state_dict = state["keys"]
    search = state_dict["run_web_search"]

    if search == "Yes":
     
        print("~-karar: sorguyu dönüştür ve web araması yap-~")
        return "transform_query"
    else:
        print("~-karar: oluştur-~")
        return "generate"
    
def format_document(doc: Document) -> str:
    return f"""
    Kaynak: {doc.metadata.get('source', 'Bilinmiyor')}
    Başlık: {doc.metadata.get('title', 'Başlık yok')}
    İçerik: {doc.page_content[:200]}...
    """

def format_state(state: dict) -> str:
    formatted = {}
    
    for key, value in state.items():
        if key == "documents":
            formatted[key] = [format_document(doc) for doc in value]
        else:
            formatted[key] = value
            
    return formatted


workflow = StateGraph(GraphState)

# Düğümleri langgraph ile tanımla
workflow.add_node("retrieve", retrieve) 
workflow.add_node("grade_documents", grade_documents)  
workflow.add_node("generate", generate) 
workflow.add_node("transform_query", transform_query)  
workflow.add_node("web_search", web_search) 

# Grafiği oluştur
workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "grade_documents")
workflow.add_conditional_edges(
    "grade_documents",
    decide_to_generate,
    {
        "transform_query": "transform_query",
        "generate": "generate",
    },
)
workflow.add_edge("transform_query", "web_search")
workflow.add_edge("web_search", "generate")
workflow.add_edge("generate", END)

app = workflow.compile()

st.title("🔄 Düzeltici RAG Ajanı")

st.text("Olası bir sorgu: Bu araştırma makalesindeki deney sonuçları ve ablasyon çalışmaları nelerdir?")

# Kullanıcı girişi
user_question = st.text_input("Lütfen sorunuzu girin:")

if user_question:
    inputs = {
        "keys": {
            "question": user_question,
        }
    }

    for output in app.stream(inputs):
        for key, value in output.items():
            with st.expander(f"Adım '{key}':"):
                st.text(pprint.pformat(format_state(value["keys"]), indent=2, width=80))

    final_generation = value['keys'].get('generation', 'Son oluşturma üretilmedi.')
    st.subheader("Son Oluşturma:")
    st.write(final_generation)
