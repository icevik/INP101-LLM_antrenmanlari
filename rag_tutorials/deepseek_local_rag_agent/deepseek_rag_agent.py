import os
import tempfile
from datetime import datetime
from typing import List
import streamlit as st
import bs4
from agno.agent import Agent
from agno.models.ollama import Ollama
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from langchain_core.embeddings import Embeddings
from agno.tools.exa import ExaTools
from agno.embedder.ollama import OllamaEmbedder


class OllamaEmbedderr(Embeddings):
    def __init__(self, model_name="snowflake-arctic-embed"):
        """
        OllamaEmbedderr'ı belirli bir modelle başlatır.

        Args:
            model_name (str): Gömme için kullanılacak modelin adı.
        """
        self.embedder = OllamaEmbedder(id=model_name, dimensions=1024)

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return [self.embed_query(text) for text in texts]

    def embed_query(self, text: str) -> List[float]:
        return self.embedder.get_embedding(text)


# Sabitler
COLLECTION_NAME = "test-deepseek-r1"


# Streamlit Uygulaması Başlatma
st.title("🐋 Deepseek Yerel RAG Akıl Yürütme Ajanı")

# Oturum Durumu Başlatma
if 'google_api_key' not in st.session_state:
    st.session_state.google_api_key = ""
if 'qdrant_api_key' not in st.session_state:
    st.session_state.qdrant_api_key = ""
if 'qdrant_url' not in st.session_state:
    st.session_state.qdrant_url = ""
if 'model_version' not in st.session_state:
    st.session_state.model_version = "deepseek-r1:1.5b"  # Varsayılan olarak daha hafif model
if 'vector_store' not in st.session_state:
    st.session_state.vector_store = None
if 'processed_documents' not in st.session_state:
    st.session_state.processed_documents = []
if 'history' not in st.session_state:
    st.session_state.history = []
if 'exa_api_key' not in st.session_state:
    st.session_state.exa_api_key = ""
if 'use_web_search' not in st.session_state:
    st.session_state.use_web_search = False
if 'force_web_search' not in st.session_state:
    st.session_state.force_web_search = False
if 'similarity_threshold' not in st.session_state:
    st.session_state.similarity_threshold = 0.7
if 'rag_enabled' not in st.session_state:
    st.session_state.rag_enabled = True  # RAG varsayılan olarak etkin


# Kenar Çubuğu Yapılandırması
st.sidebar.header("🤖 Ajan Yapılandırması")

# Model Seçimi
st.sidebar.header("📦 Model Seçimi")
model_help = """
- 1.5b: Daha hafif model, çoğu dizüstü bilgisayar için uygun
- 7b: Daha yetenekli ancak daha iyi GPU/RAM gerektirir

Donanım yeteneklerinize göre seçim yapın.
"""
st.session_state.model_version = st.sidebar.radio(
    "Model Sürümünü Seçin",
    options=["deepseek-r1:1.5b", "deepseek-r1:7b"],
    help=model_help
)
st.sidebar.info("Sırasıyla ollama pull deepseek-r1:7b veya deepseek-r1:1.5b komutunu çalıştırın")

# RAG Modu Geçişi
st.sidebar.header("🔍 RAG Yapılandırması")
st.session_state.rag_enabled = st.sidebar.toggle("RAG Modunu Etkinleştir", value=st.session_state.rag_enabled)

# Sohbet Geçmişini Temizleme Düğmesi
if st.sidebar.button("🗑️ Sohbet Geçmişini Temizle"):
    st.session_state.history = []
    st.rerun()

# RAG etkinse API Yapılandırmasını Göster
if st.session_state.rag_enabled:
    st.sidebar.header("🔑 API Yapılandırması")
    qdrant_api_key = st.sidebar.text_input("Qdrant API Anahtarı", type="password", value=st.session_state.qdrant_api_key)
    qdrant_url = st.sidebar.text_input("Qdrant URL", 
                                     placeholder="https://your-cluster.cloud.qdrant.io:6333",
                                     value=st.session_state.qdrant_url)

    # Oturum durumunu güncelle
    st.session_state.qdrant_api_key = qdrant_api_key
    st.session_state.qdrant_url = qdrant_url
    
    # Arama Yapılandırması (sadece RAG modunda gösterilir)
    st.sidebar.header("🎯 Arama Yapılandırması")
    st.session_state.similarity_threshold = st.sidebar.slider(
        "Belge Benzerlik Eşiği",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        help="Düşük değerler daha fazla belge döndürür ancak daha az ilgili olabilir. Yüksek değerler daha katıdır."
    )

# Kenar çubuğu yapılandırma bölümüne, mevcut API girişlerinden sonra ekleyin

st.sidebar.header("🌐 Web Arama Yapılandırması")
st.session_state.use_web_search = st.sidebar.checkbox("Web Arama Yedeklemesini Etkinleştir", value=st.session_state.use_web_search)

if st.session_state.use_web_search:
    exa_api_key = st.sidebar.text_input(
        "Exa AI API Anahtarı", 
        type="password",
        value=st.session_state.exa_api_key,
        help="İlgili belge bulunamadığında web arama yedeklemesi için gerekli"
    )
    st.session_state.exa_api_key = exa_api_key
    
    # İsteğe bağlı alan adı filtreleme
    default_domains = ["arxiv.org", "wikipedia.org", "github.com", "medium.com"]
    custom_domains = st.sidebar.text_input(
        "Özel alan adları (virgülle ayrılmış)", 
        value=",".join(default_domains),
        help="Aranacak alan adlarını girin, örn.: arxiv.org,wikipedia.org"
    )
    search_domains = [d.strip() for d in custom_domains.split(",") if d.strip()]

# Arama Yapılandırması RAG modu kontrolü içine taşındı


# Yardımcı Fonksiyonlar
def init_qdrant() -> QdrantClient | None:
    """Yapılandırılmış ayarlarla Qdrant istemcisini başlatır.

    Returns:
        QdrantClient: Başarılı olursa başlatılmış Qdrant istemcisi.
        None: Başlatma başarısız olursa.
    """
    if not all([st.session_state.qdrant_api_key, st.session_state.qdrant_url]):
        return None
    try:
        return QdrantClient(
            url=st.session_state.qdrant_url,
            api_key=st.session_state.qdrant_api_key,
            timeout=60
        )
    except Exception as e:
        st.error(f"🔴 Qdrant bağlantısı başarısız: {str(e)}")
        return None


# Belge İşleme Fonksiyonları
def process_pdf(file) -> List:
    """PDF dosyasını işler ve kaynak meta verilerini ekler."""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(file.getvalue())
            loader = PyPDFLoader(tmp_file.name)
            documents = loader.load()
            
            # Kaynak meta verilerini ekle
            for doc in documents:
                doc.metadata.update({
                    "source_type": "pdf",
                    "file_name": file.name,
                    "timestamp": datetime.now().isoformat()
                })
                
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
            return text_splitter.split_documents(documents)
    except Exception as e:
        st.error(f"📄 PDF işleme hatası: {str(e)}")
        return []


def process_web(url: str) -> List:
    """Web URL'sini işler ve kaynak meta verilerini ekler."""
    try:
        loader = WebBaseLoader(
            web_paths=(url,),
            bs_kwargs=dict(
                parse_only=bs4.SoupStrainer(
                    class_=("post-content", "post-title", "post-header", "content", "main")
                )
            )
        )
        documents = loader.load()
        
        # Kaynak meta verilerini ekle
        for doc in documents:
            doc.metadata.update({
                "source_type": "url",
                "url": url,
                "timestamp": datetime.now().isoformat()
            })
            
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        return text_splitter.split_documents(documents)
    except Exception as e:
        st.error(f"🌐 Web işleme hatası: {str(e)}")
        return []


# Vektör Deposu Yönetimi
def create_vector_store(client, texts):
    """Belgelerle vektör deposunu oluşturur ve başlatır."""
    try:
        # Gerekirse koleksiyon oluştur
        try:
            client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(
                    size=1024,  
                    distance=Distance.COSINE
                )
            )
            st.success(f"📚 Yeni koleksiyon oluşturuldu: {COLLECTION_NAME}")
        except Exception as e:
            if "already exists" not in str(e).lower():
                raise e
        
        # Vektör deposunu başlat
        vector_store = QdrantVectorStore(
            client=client,
            collection_name=COLLECTION_NAME,
            embedding=OllamaEmbedderr()
        )
        
        # Belgeleri ekle
        with st.spinner('📤 Belgeler Qdrant\'a yükleniyor...'):
            vector_store.add_documents(texts)
            st.success("✅ Belgeler başarıyla depolandı!")
            return vector_store
            
    except Exception as e:
        st.error(f"🔴 Vektör deposu hatası: {str(e)}")
        return None

def get_web_search_agent() -> Agent:
    """Web arama ajanını başlatır."""
    return Agent(
        name="Web Arama Ajanı",
        model=Ollama(id="llama3.2"),
        tools=[ExaTools(
            api_key=st.session_state.exa_api_key,
            include_domains=search_domains,
            num_results=5
        )],
        instructions="""Sen bir web arama uzmanısın. Görevin:
        1. Sorgu hakkında ilgili bilgileri web'de ara
        2. En ilgili bilgileri derle ve özetle
        3. Yanıtına kaynakları dahil et
        """,
        show_tool_calls=True,
        markdown=True,
    )


def get_rag_agent() -> Agent:
    """Ana RAG ajanını başlatır."""
    return Agent(
        name="DeepSeek RAG Ajanı",
        model=Ollama(id=st.session_state.model_version),
        instructions="""Sen doğru cevaplar sağlamada uzmanlaşmış Akıllı bir Ajansın.

        Bir soru sorulduğunda:
        - Soruyu analiz et ve bildiğin şeylerle cevapla.
        
        Belgelerden bağlam verildiğinde:
        - Sağlanan belgelerdeki bilgilere odaklan
        - Kesin ol ve belirli detayları alıntıla
        
        Web arama sonuçları verildiğinde:
        - Bilginin web aramasından geldiğini açıkça belirt
        - Bilgiyi net bir şekilde sentezle
        
        Yanıtlarında her zaman yüksek doğruluk ve netlik sağla.
        """,
        show_tool_calls=True,
        markdown=True,
    )




def check_document_relevance(query: str, vector_store, threshold: float = 0.7) -> tuple[bool, List]:

    if not vector_store:
        return False, []
        
    retriever = vector_store.as_retriever(
        search_type="similarity_score_threshold",
        search_kwargs={"k": 5, "score_threshold": threshold}
    )
    docs = retriever.invoke(query)
    return bool(docs), docs


chat_col, toggle_col = st.columns([0.9, 0.1])

with chat_col:
    prompt = st.chat_input("Belgeleriniz hakkında soru sorun..." if st.session_state.rag_enabled else "Bana herhangi bir şey sorun...")

with toggle_col:
    st.session_state.force_web_search = st.toggle('🌐', help="Web aramasını zorla")

# RAG etkinse kontrol et 
if st.session_state.rag_enabled:
    qdrant_client = init_qdrant()
    
    # Dosya/URL Yükleme Bölümü
    st.sidebar.header("📁 Veri Yükleme")
    uploaded_file = st.sidebar.file_uploader("PDF Yükle", type=["pdf"])
    web_url = st.sidebar.text_input("Veya URL girin")
    
    # Belgeleri işle
    if uploaded_file:
        file_name = uploaded_file.name
        if file_name not in st.session_state.processed_documents:
            with st.spinner('PDF işleniyor...'):
                texts = process_pdf(uploaded_file)
                if texts and qdrant_client:
                    if st.session_state.vector_store:
                        st.session_state.vector_store.add_documents(texts)
                    else:
                        st.session_state.vector_store = create_vector_store(qdrant_client, texts)
                    st.session_state.processed_documents.append(file_name)
                    st.success(f"✅ PDF eklendi: {file_name}")

    if web_url:
        if web_url not in st.session_state.processed_documents:
            with st.spinner('URL işleniyor...'):
                texts = process_web(web_url)
                if texts and qdrant_client:
                    if st.session_state.vector_store:
                        st.session_state.vector_store.add_documents(texts)
                    else:
                        st.session_state.vector_store = create_vector_store(qdrant_client, texts)
                    st.session_state.processed_documents.append(web_url)
                    st.success(f"✅ URL eklendi: {web_url}")

    # Kenar çubuğunda kaynakları göster
    if st.session_state.processed_documents:
        st.sidebar.header("📚 İşlenmiş Kaynaklar")
        for source in st.session_state.processed_documents:
            if source.endswith('.pdf'):
                st.sidebar.text(f"📄 {source}")
            else:
                st.sidebar.text(f"🌐 {source}")

if prompt:
    # Kullanıcı mesajını geçmişe ekle
    st.session_state.history.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    if st.session_state.rag_enabled:

            # Mevcut RAG akışı değişmeden kalır
            with st.spinner("🤔Sorgu Değerlendiriliyor..."):
                try:
                    rewritten_query = prompt
                    
                    with st.expander("Sorgu değerlendiriliyor"):
                        st.write(f"Kullanıcı Sorgusu: {prompt}")
                except Exception as e:
                    st.error(f"❌ Sorgu yeniden yazma hatası: {str(e)}")
                    rewritten_query = prompt

            # Adım 2: force_web_search geçişine göre arama stratejisini seç
            context = ""
            docs = []
            if not st.session_state.force_web_search and st.session_state.vector_store:
                # Önce belge aramasını dene
                retriever = st.session_state.vector_store.as_retriever(
                    search_type="similarity_score_threshold",
                    search_kwargs={
                        "k": 5, 
                        "score_threshold": st.session_state.similarity_threshold
                    }
                )
                docs = retriever.invoke(rewritten_query)
                if docs:
                    context = "\n\n".join([d.page_content for d in docs])
                    st.info(f"📊 {len(docs)} ilgili belge bulundu (benzerlik > {st.session_state.similarity_threshold})")
                elif st.session_state.use_web_search:
                    st.info("🔄 Veritabanında ilgili belge bulunamadı, web aramasına geçiliyor...")

            # Adım 3: Web aramasını şu durumlarda kullan:
            # 1. Web araması geçişi ile ZORLA açıksa, veya
            # 2. İlgili belge bulunamadı VE web araması ayarlarda etkinse
            if (st.session_state.force_web_search or not context) and st.session_state.use_web_search and st.session_state.exa_api_key:
                with st.spinner("🔍 Web aranıyor..."):
                    try:
                        web_search_agent = get_web_search_agent()
                        web_results = web_search_agent.run(rewritten_query).content
                        if web_results:
                            context = f"Web Arama Sonuçları:\n{web_results}"
                            if st.session_state.force_web_search:
                                st.info("ℹ️ Geçiş ile istenildiği gibi web araması kullanılıyor.")
                            else:
                                st.info("ℹ️ İlgili belge bulunamadığı için web araması yedeklemesi kullanılıyor.")
                    except Exception as e:
                        st.error(f"❌ Web arama hatası: {str(e)}")

            # Adım 4: RAG ajanını kullanarak yanıt oluştur
            with st.spinner("🤖 Düşünülüyor..."):
                try:
                    rag_agent = get_rag_agent()
                    
                    if context:
                        full_prompt = f"""Bağlam: {context}

Orijinal Soru: {prompt}
Lütfen mevcut bilgilere dayanarak kapsamlı bir yanıt verin."""
                    else:
                        full_prompt = f"Orijinal Soru: {prompt}\n"
                        st.info("ℹ️ Belgelerde veya web aramasında ilgili bilgi bulunamadı.")

                    response = rag_agent.run(full_prompt)
                    
                    # Asistan yanıtını geçmişe ekle
                    st.session_state.history.append({
                        "role": "assistant",
                        "content": response.content
                    })
                    
                    # Asistan yanıtını göster
                    with st.chat_message("assistant"):
                        st.write(response.content)
                        
                        # Kaynaklar varsa göster
                        if not st.session_state.force_web_search and 'docs' in locals() and docs:
                            with st.expander("🔍 Belge kaynaklarını gör"):
                                for i, doc in enumerate(docs, 1):
                                    source_type = doc.metadata.get("source_type", "unknown")
                                    source_icon = "📄" if source_type == "pdf" else "🌐"
                                    source_name = doc.metadata.get("file_name" if source_type == "pdf" else "url", "unknown")
                                    st.write(f"{source_icon} Kaynak {i} {source_name}'den:")
                                    st.write(f"{doc.page_content[:200]}...")

                except Exception as e:
                    st.error(f"❌ Yanıt oluşturma hatası: {str(e)}")

    else:
        # RAG olmadan basit mod
        with st.spinner("🤖 Düşünülüyor..."):
            try:
                rag_agent = get_rag_agent()
                web_search_agent = get_web_search_agent() if st.session_state.use_web_search else None
                
                # Zorlanmış veya etkinse web aramasını işle
                context = ""
                if st.session_state.force_web_search and web_search_agent:
                    with st.spinner("🔍 Web aranıyor..."):
                        try:
                            web_results = web_search_agent.run(prompt).content
                            if web_results:
                                context = f"Web Arama Sonuçları:\n{web_results}"
                                st.info("ℹ️ İstendiği gibi web araması kullanılıyor.")
                        except Exception as e:
                            st.error(f"❌ Web arama hatası: {str(e)}")
                
                # Yanıt oluştur
                if context:
                    full_prompt = f"""Bağlam: {context}

Soru: {prompt}

Lütfen mevcut bilgilere dayanarak kapsamlı bir yanıt verin."""
                else:
                    full_prompt = prompt

                response = rag_agent.run(full_prompt)
                response_content = response.content
                
                # Düşünme sürecini ve son yanıtı çıkar
                import re
                think_pattern = r'<think>(.*?)</think>'
                think_match = re.search(think_pattern, response_content, re.DOTALL)
                
                if think_match:
                    thinking_process = think_match.group(1).strip()
                    final_response = re.sub(think_pattern, '', response_content, flags=re.DOTALL).strip()
                else:
                    thinking_process = None
                    final_response = response_content
                
                # Asistan yanıtını geçmişe ekle (sadece son yanıt)
                st.session_state.history.append({
                    "role": "assistant",
                    "content": final_response
                })
                
                # Asistan yanıtını göster
                with st.chat_message("assistant"):
                    if thinking_process:
                        with st.expander("🤔 Düşünme sürecini gör"):
                            st.markdown(thinking_process)
                    st.markdown(final_response)

            except Exception as e:
                st.error(f"❌ Yanıt oluşturma hatası: {str(e)}")

else:
    st.warning("Doğrudan r1 ile yerel olarak konuşabilirsiniz! Belgeleri yüklemek için RAG modunu açın!")