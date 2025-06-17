from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from uuid import uuid4
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.tools.retriever import create_retriever_tool

from typing import Annotated, Literal, Sequence
from typing_extensions import TypedDict
from functools import partial

from langchain import hub
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph.message import add_messages
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from pydantic import BaseModel, Field

from langgraph.graph import END, StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition

import streamlit as st

st.set_page_config(page_title="Yapay Zeka Blog Arama", page_icon=":mag_right:")
st.header(":blue[LangGraph ile Agentic RAG:] :green[Yapay Zeka Blog Arama]")

# Oturum durumu değişkenlerini başlat
if 'qdrant_host' not in st.session_state:
    st.session_state.qdrant_host = ""
if 'qdrant_api_key' not in st.session_state:
    st.session_state.qdrant_api_key = ""
if 'gemini_api_key' not in st.session_state:
    st.session_state.gemini_api_key = ""

def set_sidebar():
    """API anahtarları ve yapılandırma için kenar çubuğunu ayarla."""
    with st.sidebar:
        st.subheader("API Yapılandırması")
        
        qdrant_host = st.text_input("Qdrant Host URL'nizi girin:", type="password")
        qdrant_api_key = st.text_input("Qdrant API anahtarınızı girin:", type="password")
        gemini_api_key = st.text_input("Gemini API anahtarınızı girin:", type="password")

        if st.button("Tamam"):
            if qdrant_host and qdrant_api_key and gemini_api_key:
                st.session_state.qdrant_host = qdrant_host
                st.session_state.qdrant_api_key = qdrant_api_key
                st.session_state.gemini_api_key = gemini_api_key
                st.success("API anahtarları kaydedildi!")
            else:
                st.warning("Lütfen tüm API alanlarını doldurun")

def initialize_components():
    """API anahtarları gerektiren bileşenleri başlat"""
    if not all([st.session_state.qdrant_host, 
               st.session_state.qdrant_api_key, 
               st.session_state.gemini_api_key]):
        return None, None, None

    try:
        # API anahtarı ile gömme modelini başlat
        embedding_model = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=st.session_state.gemini_api_key
        )

        # Qdrant istemcisini başlat
        client = QdrantClient(
            st.session_state.qdrant_host,
            api_key=st.session_state.qdrant_api_key
        )

        # Vektör deposunu başlat
        db = QdrantVectorStore(
            client=client,
            collection_name="qdrant_db",
            embedding=embedding_model
        )

        return embedding_model, client, db
        
    except Exception as e:
        st.error(f"Başlatma hatası: {str(e)}")
        return None, None, None

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

# Kenarlar
## İlgiyi Kontrol Et
def grade_documents(state) -> Literal["generate", "rewrite"]:
    """
    Alınan belgelerin soruyla ilgili olup olmadığını belirler.

    Args:
        state (messages): Mevcut durum

    Returns:
        str: Belgelerin ilgili olup olmadığına dair bir karar
    """

    print("---İLGİYİ KONTROL ET---")

    # Veri modeli
    class grade(BaseModel):
        """İlgi kontrolü için ikili puan."""

        binary_score: str = Field(description="İlgi puanı 'evet' veya 'hayır'")

    # LLM
    model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, temperature=0, model="gemini-2.0-flash", streaming=True)

    # Araç ve doğrulama ile LLM
    llm_with_tool = model.with_structured_output(grade)

    # İstek
    prompt = PromptTemplate(
        template="""Alınan bir belgenin kullanıcı sorusuyla ilgisini değerlendiren bir değerlendiricisiniz. \n 
        İşte alınan belge: \n\n {context} \n\n
        İşte kullanıcı sorusu: {question} \n
        Belge, kullanıcı sorusuyla ilgili anahtar kelime(ler) veya anlamsal anlam içeriyorsa, ilgili olarak değerlendirin. \n
        Belgenin soruyla ilgili olup olmadığını belirtmek için 'evet' veya 'hayır' ikili puanı verin.""",
        input_variables=["context", "question"],
    )

    # Zincir
    chain = prompt | llm_with_tool

    messages = state["messages"]
    last_message = messages[-1]

    question = messages[0].content
    docs = last_message.content

    scored_result = chain.invoke({"question": question, "context": docs})

    score = scored_result.binary_score

    if score == "evet":
        print("---KARAR: BELGELER İLGİLİ---")
        return "generate"

    else:
        print("---KARAR: BELGELER İLGİLİ DEĞİL---")
        print(score)
        return "rewrite"
    
# Düğümler
## ajan düğümü
def agent(state, tools):
    """
    Mevcut duruma göre bir yanıt oluşturmak için ajan modelini çağırır. Verilen
    soruya göre, alıcı aracını kullanarak almayı veya basitçe sonlandırmayı kararlaştıracaktır.

    Args:
        state (messages): Mevcut durum

    Returns:
        dict: Ajan yanıtı mesajlara eklenmiş güncellenmiş durum
    """
    print("---AJANI ÇAĞIR---")
    messages = state["messages"]
    model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, temperature=0, streaming=True, model="gemini-2.0-flash")
    model = model.bind_tools(tools)
    response = model.invoke(messages)
    
    # Mevcut listeye ekleneceği için bir liste döndürüyoruz
    return {"messages": [response]}

## yeniden yazma düğümü
def rewrite(state):
    """
    Daha iyi bir soru üretmek için sorguyu dönüştürür.

    Args:
        state (messages): Mevcut durum

    Returns:
        dict: Yeniden ifade edilmiş soru ile güncellenmiş durum
    """

    print("---SORUYU DÖNÜŞTÜR---")
    messages = state["messages"]
    question = messages[0].content

    msg = [
        HumanMessage(
            content=f""" \n 
                    Girdiye bakın ve altta yatan anlamsal niyet / anlam hakkında akıl yürütmeye çalışın. \n 
                    İşte başlangıç sorusu:
                    \n ------- \n
                    {question} 
                    \n ------- \n
                    Geliştirilmiş bir soru oluşturun: """,
        )
    ]

    # Değerlendirici
    model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, temperature=0, model="gemini-2.0-flash", streaming=True)
    response = model.invoke(msg)
    return {"messages": [response]}

## oluşturma düğümü
def generate(state):
    """
    Yanıt oluştur

    Args:
        state (messages): Mevcut durum

    Returns:
         dict: Yeniden ifade edilmiş soru ile güncellenmiş durum
    """
    print("---OLUŞTUR---")
    messages = state["messages"]
    question = messages[0].content
    last_message = messages[-1]

    docs = last_message.content

    # Bir Sohbet İstek Şablonu başlat
    prompt_template = hub.pull("rlm/rag-prompt")

    # Bir Oluşturucu başlat (yani Sohbet Modeli)
    chat_model = ChatGoogleGenerativeAI(api_key=st.session_state.gemini_api_key, model="gemini-2.0-flash", temperature=0, streaming=True)

    # Bir Çıktı Ayrıştırıcı başlat
    output_parser = StrOutputParser()
    
    # RAG Zinciri
    rag_chain = prompt_template | chat_model | output_parser

    response = rag_chain.invoke({"context": docs, "question": question})
    
    return {"messages": [response]}

# grafik fonksiyonu
def get_graph(retriever_tool):
    tools = [retriever_tool]  # Araçlar listesini burada oluştur
    
    # Yeni bir grafik tanımla
    workflow = StateGraph(AgentState)

    # Ajan fonksiyonuna araçları geçirmek için partial kullan
    workflow.add_node("agent", partial(agent, tools=tools))
    
    # Grafik kurulumunun geri kalanı aynı kalır
    retrieve = ToolNode(tools)
    workflow.add_node("retrieve", retrieve)
    workflow.add_node("rewrite", rewrite)  # Soruyu yeniden yazma
    workflow.add_node(
        "generate", generate
    )  # Belgelerin ilgili olduğunu bildikten sonra yanıt oluşturma
    # Almayı kararlaştırmak için ajan düğümünü çağır
    workflow.add_edge(START, "agent")

    # Almayı kararlaştır
    workflow.add_conditional_edges(
        "agent",
        # Ajan kararını değerlendir
        tools_condition,
        {
            # Koşul çıktılarını grafiğimizdeki düğümlere çevir
            "tools": "retrieve",
            END: END,
        },
    )

    # `action` düğümü çağrıldıktan sonra alınan kenarlar.
    workflow.add_conditional_edges(
        "retrieve",
        # Ajan kararını değerlendir
        grade_documents,
    )
    workflow.add_edge("generate", END)
    workflow.add_edge("rewrite", "agent")

    # Derle
    graph = workflow.compile()

    return graph

def generate_message(graph, inputs):
    generated_message = ""

    for output in graph.stream(inputs):
        for key, value in output.items():
            if key == "generate" and isinstance(value, dict):
                generated_message = value.get("messages", [""])[0]
    
    return generated_message

def add_documents_to_qdrant(url, db):
    try:
        docs = WebBaseLoader(url).load()
        text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
            chunk_size=100, chunk_overlap=50
        )
        doc_chunks = text_splitter.split_documents(docs)
        uuids = [str(uuid4()) for _ in range(len(doc_chunks))]
        db.add_documents(documents=doc_chunks, ids=uuids)
        return True
    except Exception as e:
        st.error(f"Belge ekleme hatası: {str(e)}")
        return False

def main():
    set_sidebar()

    # API anahtarlarının ayarlanıp ayarlanmadığını kontrol et
    if not all([st.session_state.qdrant_host, 
                st.session_state.qdrant_api_key, 
                st.session_state.gemini_api_key]):
        st.warning("Lütfen önce kenar çubuğunda API anahtarlarınızı yapılandırın")
        return

    # Bileşenleri başlat
    embedding_model, client, db = initialize_components()
    if not all([embedding_model, client, db]):
        return

    # Alıcı ve araçları başlat
    retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})
    retriever_tool = create_retriever_tool(
        retriever,
        "retrieve_blog_posts",
        "LLM'ler, LLM ajanları, istek mühendisliği ve LLM'lere yönelik düşmanca saldırılar hakkında blog gönderileri hakkında bilgi arayın ve döndürün.",
    )
    tools = [retriever_tool]

    # URL giriş bölümü
    url = st.text_input(
        ":link: Blog bağlantısını yapıştırın:",
        placeholder="örn., https://lilianweng.github.io/posts/2023-06-23-agent/"
    )
    if st.button("URL Gir"):
        if url:
            with st.spinner("Belgeler işleniyor..."):
                if add_documents_to_qdrant(url, db):
                    st.success("Belgeler başarıyla eklendi!")
                else:
                    st.error("Belgeler eklenemedi")
        else:
            st.warning("Lütfen bir URL girin")

    # Sorgu bölümü
    graph = get_graph(retriever_tool)
    query = st.text_area(
        ":bulb: Blog gönderisi hakkında sorgunuzu girin:",
        placeholder="örn., Lilian Weng, ajan belleği türleri hakkında ne diyor?"
    )

    if st.button("Sorguyu Gönder"):
        if not query:
            st.warning("Lütfen bir sorgu girin")
            return

        inputs = {"messages": [HumanMessage(content=query)]}
        with st.spinner("Yanıt oluşturuluyor..."):
            try:
                response = generate_message(graph, inputs)
                st.write(response)
            except Exception as e:
                st.error(f"Yanıt oluşturma hatası: {str(e)}")

    st.markdown("---")
    st.write(":blue-background[LangChain] | :blue-background[LangGraph] ile [Charan](https://www.linkedin.com/in/codewithcharan/) tarafından oluşturuldu")

if __name__ == "__main__":
    main()