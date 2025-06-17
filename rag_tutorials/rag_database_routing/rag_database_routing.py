import os
from typing import List, Dict, Any, Literal, Optional
from dataclasses import dataclass
import streamlit as st
from langchain_core.documents import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Qdrant
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
import tempfile
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from langchain.schema import HumanMessage
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain import hub
from langgraph.prebuilt import create_react_agent
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.language_models import BaseLanguageModel
from langchain.prompts import ChatPromptTemplate
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

def init_session_state():
    """Oturum durumu değişkenlerini başlat"""
    if 'openai_api_key' not in st.session_state:
        st.session_state.openai_api_key = ""
    if 'qdrant_url' not in st.session_state:
        st.session_state.qdrant_url = ""
    if 'qdrant_api_key' not in st.session_state:
        st.session_state.qdrant_api_key = ""
    if 'embeddings' not in st.session_state:
        st.session_state.embeddings = None
    if 'llm' not in st.session_state:
        st.session_state.llm = None
    if 'databases' not in st.session_state:
        st.session_state.databases = {}

init_session_state()

DatabaseType = Literal["products", "support", "finance"]
PERSIST_DIRECTORY = "db_storage"

@dataclass
class CollectionConfig:
    name: str
    description: str
    collection_name: str  # Qdrant koleksiyon adı olarak kullanılacak

# Koleksiyon yapılandırmaları
COLLECTIONS: Dict[DatabaseType, CollectionConfig] = {
    "products": CollectionConfig(
        name="Ürün Bilgileri",
        description="Ürün detayları, özellikleri ve özellikler",
        collection_name="products_collection"
    ),
    "support": CollectionConfig(
        name="Müşteri Desteği ve SSS",
        description="Müşteri desteği bilgileri, sık sorulan sorular ve kılavuzlar",
        collection_name="support_collection"
    ),
    "finance": CollectionConfig(
        name="Finansal Bilgiler",
        description="Finansal veriler, gelir, maliyetler ve yükümlülükler",
        collection_name="finance_collection"
    )
}

def initialize_models():
    """OpenAI modellerini ve Qdrant istemcisini başlat"""
    if (st.session_state.openai_api_key and 
        st.session_state.qdrant_url and 
        st.session_state.qdrant_api_key):
        
        os.environ["OPENAI_API_KEY"] = st.session_state.openai_api_key
        st.session_state.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        st.session_state.llm = ChatOpenAI(temperature=0)
        
        try:
            client = QdrantClient(
                url=st.session_state.qdrant_url,
                api_key=st.session_state.qdrant_api_key
            )
            
            # Bağlantıyı test et
            client.get_collections()
            vector_size = 1536  
            st.session_state.databases = {}
            for db_type, config in COLLECTIONS.items():
                try:
                    client.get_collection(config.collection_name)
                except Exception:
                    # Koleksiyon yoksa oluştur
                    client.create_collection(
                        collection_name=config.collection_name,
                        vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
                    )
                
                st.session_state.databases[db_type] = Qdrant(
                    client=client,
                    collection_name=config.collection_name,
                    embeddings=st.session_state.embeddings
                )
            
            return True
        except Exception as e:
            st.error(f"Qdrant'a bağlanılamadı: {str(e)}")
            return False
    return False

def process_document(file) -> List[Document]:
    """Yüklenen PDF belgesini işle"""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(file.getvalue())
            tmp_path = tmp_file.name
            
        loader = PyPDFLoader(tmp_path)
        documents = loader.load()
        
        # Geçici dosyayı temizle
        os.unlink(tmp_path)
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        texts = text_splitter.split_documents(documents)
        
        return texts
    except Exception as e:
        st.error(f"Belge işlenirken hata oluştu: {e}")
        return []

def create_routing_agent() -> Agent:
    """Phidata framework kullanarak bir yönlendirme ajanı oluşturur"""
    return Agent(
        model=OpenAIChat(
            id="gpt-4o",
            api_key=st.session_state.openai_api_key
        ),
        tools=[],
        description="""Sen bir sorgu yönlendirme uzmanısın. Tek görevin soruları analiz etmek ve hangi veritabanına yönlendirilmesi gerektiğini belirlemek.
        Tam olarak şu üç seçenekten birini yanıtlamalısın: 'products', 'support' veya 'finance'. Kullanıcının sorusu: {question}""",
        instructions=[
            "Bu kuralları kesinlikle takip et:",
            "1. Ürünler, özellikler, özellikler veya ürün detayları hakkındaki sorular için → 'products' döndür",
            "2. Yardım, rehberlik, sorun giderme veya müşteri hizmetleri, SSS veya kılavuzlar hakkındaki sorular için → 'support' döndür",
            "3. Maliyetler, gelir, fiyatlandırma veya finansal veriler, finansal raporlar ve yatırımlar hakkındaki sorular için → 'finance' döndür",
            "4. SADECE veritabanı adını döndür, başka metin veya açıklama yok",
            "5. Yönlendirme konusunda emin değilsen, boş bir yanıt döndür"
        ],
        markdown=False,
        show_tool_calls=False
    )

def route_query(question: str) -> Optional[DatabaseType]:
    """Sorguyu tüm veritabanlarında arayarak ve ilgili puanları karşılaştırarak yönlendir.
    Uygun veritabanı bulunamazsa None döndürür."""
    try:
        best_score = -1
        best_db_type = None
        all_scores = {}  # Hata ayıklama için tüm puanları sakla
        
        # Her veritabanında ara ve ilgili puanları karşılaştır
        for db_type, db in st.session_state.databases.items():
            results = db.similarity_search_with_score(
                question,
                k=3
            )
            
            if results:
                avg_score = sum(score for _, score in results) / len(results)
                all_scores[db_type] = avg_score
                
                if avg_score > best_score:
                    best_score = avg_score
                    best_db_type = db_type
        
        confidence_threshold = 0.5
        if best_score >= confidence_threshold and best_db_type:
            st.success(f"Vektör benzerliği yönlendirmesi kullanılıyor: {best_db_type} (güven: {best_score:.3f})")
            return best_db_type
            
        st.warning(f"Düşük güven puanları ({confidence_threshold}'in altında), LLM yönlendirmesine geçiliyor")
        
        # LLM yönlendirmesine geç
        routing_agent = create_routing_agent()
        response = routing_agent.run(question)
        
        db_type = (response.content
                  .strip()
                  .lower()
                  .translate(str.maketrans('', '', '`\'"')))
        
        if db_type in COLLECTIONS:
            st.success(f"LLM yönlendirme kararı kullanılıyor: {db_type}")
            return db_type
            
        st.warning("Uygun veritabanı bulunamadı, web araması yedeklemesi kullanılacak")
        return None
        
    except Exception as e:
        st.error(f"Yönlendirme hatası: {str(e)}")
        return None

def create_fallback_agent(chat_model: BaseLanguageModel):
    """Web araştırması için bir LangGraph ajanı oluştur."""
    
    def web_research(query: str) -> str:
        """Sonuç formatlaması ile web araması."""
        try:
            search = DuckDuckGoSearchRun(num_results=5)
            results = search.run(query)
            return results
        except Exception as e:
            return f"Arama başarısız: {str(e)}. Genel bilgiye dayalı yanıt sağlanıyor."

    tools = [web_research]
    
    agent = create_react_agent(model=chat_model,
                             tools=tools,
                             debug=False)
    
    return agent

def query_database(db: Qdrant, question: str) -> tuple[str, list]:
    """Veritabanını sorgula ve yanıt ve ilgili belgeleri döndür"""
    try:
        retriever = db.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 4}
        )

        relevant_docs = retriever.get_relevant_documents(question)

        if relevant_docs:
            # Hub istemi ile daha basit zincir oluşturma
            retrieval_qa_prompt = ChatPromptTemplate.from_messages([
                ("system", """Sen, sağlanan bağlama dayalı soruları yanıtlayan yardımcı bir AI asistanısın.
                             Yanıtlarında her zaman doğrudan ve özlü ol.
                             Bağlam, soruyu tam olarak yanıtlamak için yeterli bilgi içermiyorsa, bu sınırlamayı kabul et.
                             Yanıtlarını kesinlikle sağlanan bağlama dayandır ve varsayımlarda bulunmaktan kaçın."""),
                ("human", "İşte bağlam:\n{context}"),
                ("human", "Soru: {input}"),
                ("assistant", "Sağlanan bağlama dayalı sorunuzu yanıtlamanıza yardımcı olacağım."),
                ("human", "Lütfen yanıtınızı verin:"),
            ])
            combine_docs_chain = create_stuff_documents_chain(st.session_state.llm, retrieval_qa_prompt)
            retrieval_chain = create_retrieval_chain(retriever, combine_docs_chain)
            
            response = retrieval_chain.invoke({"input": question})
            return response['answer'], relevant_docs
        
        raise ValueError("Veritabanında ilgili belge bulunamadı")

    except Exception as e:
        st.error(f"Hata: {str(e)}")
        return "Bir hata oluştu. Lütfen sorunuzu yeniden ifade edin.", []
    
def _handle_web_fallback(question: str) -> tuple[str, list]:
    st.info("İlgili belge bulunamadı. Web'de aranıyor...")
    fallback_agent = create_fallback_agent(st.session_state.llm)
    
    with st.spinner('Araştırılıyor...'):
        agent_input = {
            "messages": [
                HumanMessage(content=f"Araştır ve detaylı bir yanıt ver: '{question}'")
            ],
            "is_last_step": False
        }
        
        try:
            response = fallback_agent.invoke(agent_input, config={"recursion_limit": 100})
            if isinstance(response, dict) and "messages" in response:
                answer = response["messages"][-1].content
                return f"Web Arama Sonucu:\n{answer}", []
                
        except Exception:
            # Genel LLM yanıtına geç
            fallback_response = st.session_state.llm.invoke(question).content
            return f"Web araması kullanılamıyor. Genel yanıt: {fallback_response}", []

def main():
    """Ana uygulama işlevi."""
    st.set_page_config(page_title="Veritabanı Yönlendirmeli RAG Ajanı", page_icon="📚")
    st.title("📠 Veritabanı Yönlendirmeli RAG Ajanı")
    
    # API anahtarları ve yapılandırma için kenar çubuğu
    with st.sidebar:
        st.header("Yapılandırma")
        
        # OpenAI API Anahtarı
        api_key = st.text_input(
            "OpenAI API Anahtarını Girin:",
            type="password",
            value=st.session_state.openai_api_key,
            key="api_key_input"
        )
        
        # Qdrant Yapılandırması
        qdrant_url = st.text_input(
            "Qdrant URL'sini Girin:",
            value=st.session_state.qdrant_url,
            help="Örnek: https://your-cluster.qdrant.tech"
        )
        
        qdrant_api_key = st.text_input(
            "Qdrant API Anahtarını Girin:",
            type="password",
            value=st.session_state.qdrant_api_key
        )
        
        # Oturum durumunu güncelle
        if api_key:
            st.session_state.openai_api_key = api_key
        if qdrant_url:
            st.session_state.qdrant_url = qdrant_url
        if qdrant_api_key:
            st.session_state.qdrant_api_key = qdrant_api_key
            
        # Tüm kimlik bilgileri sağlanmışsa modelleri başlat
        if (st.session_state.openai_api_key and 
            st.session_state.qdrant_url and 
            st.session_state.qdrant_api_key):
            if initialize_models():
                st.success("OpenAI ve Qdrant'a başarıyla bağlandı!")
            else:
                st.error("Başlatılamadı. Lütfen kimlik bilgilerinizi kontrol edin.")
        else:
            st.warning("Devam etmek için lütfen tüm gerekli kimlik bilgilerini girin")
            st.stop()

        st.markdown("---")

    st.header("Belge Yükleme")
    st.info("Veritabanlarını doldurmak için belgeleri yükleyin. Her sekme farklı bir veritabanına karşılık gelir.")
    tabs = st.tabs([collection_config.name for collection_config in COLLECTIONS.values()])
    
    for (collection_type, collection_config), tab in zip(COLLECTIONS.items(), tabs):
        with tab:
            st.write(collection_config.description)
            uploaded_files = st.file_uploader(
                f"{collection_config.name} için PDF belgelerini yükleyin",
                type="pdf",
                key=f"upload_{collection_type}",
                accept_multiple_files=True  
            )
            
            if uploaded_files:
                with st.spinner('Belgeler işleniyor...'):
                    all_texts = []
                    for uploaded_file in uploaded_files:
                        texts = process_document(uploaded_file)
                        all_texts.extend(texts)
                    
                    if all_texts:
                        db = st.session_state.databases[collection_type]
                        db.add_documents(all_texts)
                        st.success("Belgeler işlendi ve veritabanına eklendi!")
    
    # Sorgu bölümü
    st.header("Sorular Sorun")
    st.info("İlgili veritabanından yanıtlar bulmak için sorunuzu aşağıya girin.")
    question = st.text_input("Sorunuzu girin:")
    
    if question:
        with st.spinner('Yanıt bulunuyor...'):
            # Soruyu yönlendir
            collection_type = route_query(question)
            
            if collection_type is None:
                # Doğrudan web araması yedeklemesini kullan
                answer, relevant_docs = _handle_web_fallback(question)
                st.write("### Yanıt (web aramasından)")
                st.write(answer)
            else:
                # Yönlendirme bilgilerini göster ve veritabanını sorgula
                st.info(f"Soru yönlendiriliyor: {COLLECTIONS[collection_type].name}")
                db = st.session_state.databases[collection_type]
                answer, relevant_docs = query_database(db, question)
                st.write("### Yanıt")
                st.write(answer)

if __name__ == "__main__":
    main()
