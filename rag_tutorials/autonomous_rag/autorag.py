import streamlit as st
import nest_asyncio
from io import BytesIO
from agno.agent import Agent
from agno.document.reader.pdf_reader import PDFReader
from agno.models.openai import OpenAIChat
from agno.knowledge.pdf_url import PDFUrlKnowledgeBase
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.embedder.openai import OpenAIEmbedder
from agno.vectordb.pgvector import PgVector, SearchType
from agno.storage.agent.postgres import PostgresAgentStorage

# İç içe olay döngülerine izin vermek için nest_asyncio uygulaması, Streamlit'te asenkron fonksiyonları çalıştırmak için gerekli
nest_asyncio.apply()

# PostgreSQL için veritabanı bağlantı dizesi
DB_URL = "postgresql+psycopg://ai:ai@localhost:5532/ai"

# Asistanı kurmak için fonksiyon, kaynak verimliliği için önbelleğe alma kullanır
@st.cache_resource
def setup_assistant(api_key: str) -> Agent:
    """Kaynak verimliliği için önbelleğe alma ile bir AI Asistan ajanını başlatır ve döndürür.

    Bu fonksiyon, OpenAI GPT-4o-mini modelini kullanarak bir AI Asistan ajanı kurar 
    ve onu bir bilgi tabanı, depolama ve web arama araçlarıyla yapılandırır. 
    Asistan, interneti sorgulamadan önce bilgi tabanını aramak üzere tasarlanmıştır, 
    net ve özlü cevaplar sağlar.

    Args:
        api_key (str): OpenAI hizmetlerine erişmek için gerekli API anahtarı.

    Returns:
        Agent: Bir dil modeli, bilgi tabanı, depolama ve gelişmiş işlevsellik için 
        ek araçlarla yapılandırılmış başlatılmış bir Asistan ajanı."""
    llm = OpenAIChat(id="gpt-4o-mini", api_key=api_key)
    # Asistanı depolama, bilgi tabanı ve araçlarla kur
    return Agent(
        id="auto_rag_agent",  # Asistanın adı
        model=llm,  # Kullanılacak dil modeli
        storage=PostgresAgentStorage(table_name="auto_rag_storage", db_url=DB_URL),  
        knowledge_base=PDFUrlKnowledgeBase(
            vector_db=PgVector(
                db_url=DB_URL,  
                collection="auto_rag_docs",  
                embedder=OpenAIEmbedder(id="text-embedding-ada-002", dimensions=1536, api_key=api_key),  
            ),
            num_documents=3,  
        ),
        tools=[DuckDuckGoTools()],  # DuckDuckGo aracılığıyla web araması için ek araç
        instructions=[
            "Önce bilgi tabanınızı arayın.",  
            "Bulunamazsa, interneti arayın.",  
            "Net ve özlü cevaplar verin.",  
        ],
        show_tool_calls=True,  
        search_knowledge=True,  
        markdown=True,  
        debug_mode=True,  
    )

# Bilgi tabanına bir PDF belgesi eklemek için fonksiyon
def add_document(agent: Agent, file: BytesIO):
    """Ajanın bilgi tabanına bir PDF belgesi ekler.

    Bu fonksiyon, bir dosya benzeri nesneden bir PDF belgesini okur ve içeriğini belirtilen ajanın bilgi tabanına ekler. 
    Belge başarıyla okunursa, içerik mevcut verileri güncelleme seçeneğiyle bilgi tabanına yüklenir.

    Args:
        agent (Agent): Bilgi tabanı güncellenecek ajan.
        file (BytesIO): Eklenecek PDF belgesini içeren dosya benzeri nesne.

    Returns:
        None: Fonksiyon bir değer döndürmez ancak işlemin başarılı olup olmadığı hakkında geri bildirim sağlar."""
    reader = PDFReader()
    docs = reader.read(file)
    if docs:
        agent.knowledge_base.load_documents(docs, upsert=True)
        st.success("Belge bilgi tabanına eklendi.")
    else:
        st.error("Belge okunamadı.")

# Asistanı sorgulamak ve bir yanıt döndürmek için fonksiyon
def query_assistant(agent: Agent, question: str) -> str:
    """Asistanı sorgular ve bir yanıt döndürür.

    Args:
        agent (Agent): Sorguyu işlemek için kullanılan Agent sınıfının bir örneği.
        question (str): Asistana sorulacak soru.

    Returns:
        str: Asistanın verilen soru için oluşturduğu yanıt."""
    return "".join([delta for delta in agent.run(question)])

# Streamlit uygulaması düzeni ve etkileşimleri için ana fonksiyon
def main():
    """Streamlit uygulaması için düzeni ve etkileşimleri yöneten ana fonksiyon.

    Bu fonksiyon, Streamlit uygulaması yapılandırmasını ayarlar, OpenAI API anahtarı, 
    PDF yüklemeleri ve kullanıcı soruları gibi kullanıcı girdilerini işler ve GPT-4o 
    tabanlı otonom bir bilgi tabanı destekli üretim (RAG) asistanıyla etkileşime girer.
    
    Uygulama, kullanıcıların bilgi tabanını geliştirmek için PDF belgeleri yüklemesine ve 
    oluşturulan yanıtları almak için sorular göndermesine olanak tanır.

    Side Effects:
        - Streamlit sayfasını ve başlığını yapılandırır.
        - Kullanıcıları bir OpenAI API anahtarı ve soru girmeye teşvik eder.
        - Kullanıcıların PDF belgeleri yüklemesine izin verir.
        - Bir asistanı sorgulayarak oluşturulan yanıtları görüntüler.

    Raises:
        StreamlitWarning: OpenAI API anahtarı sağlanmazsa."""
    st.set_page_config(page_title="AutoRAG", layout="wide")
    st.title("🤖 Auto-RAG: GPT-4o ile Otonom RAG")

    api_key = st.sidebar.text_input("OpenAI API Anahtarınızı Girin 🔑", type="password")
    
    if not api_key:
        st.sidebar.warning("Devam etmek için OpenAI API Anahtarınızı girin.")
        st.stop()

    assistant = setup_assistant(api_key)
    
    uploaded_file = st.sidebar.file_uploader("📄 PDF Yükle", type=["pdf"])
    
    if uploaded_file and st.sidebar.button("🛠️ Bilgi Tabanına Ekle"):
        add_document(assistant, BytesIO(uploaded_file.read()))

    question = st.text_input("💬 Sorunuzu Sorun:")
    
    # Kullanıcı bir soru gönderdiğinde, asistanı bir yanıt için sorgula
    if st.button("🔍 Yanıt Al"):
        # Sorunun boş olmadığından emin ol
        if question.strip():
            with st.spinner("🤔 Düşünüyor..."):
                # Asistanı sorgula ve yanıtı görüntüle
                answer = query_assistant(assistant, question)
                st.write("📝 **Yanıt:**", answer.content)
        else:
            # Soru girişi boşsa bir hata göster
            st.error("Lütfen bir soru girin.")

# Uygulamanın giriş noktası
if __name__ == "__main__":
    main()
