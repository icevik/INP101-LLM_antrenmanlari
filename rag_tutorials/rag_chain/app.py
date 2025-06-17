import os
import streamlit as st

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters.sentence_transformers import SentenceTransformersTokenTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# Embedding modelini başlat
embedding_model = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

# Farmakoloji veritabanını başlat
db = Chroma(collection_name="pharma_database",
            embedding_function=embedding_model,
            persist_directory='./pharma_db')

def format_docs(docs):
    """Belge nesnelerinin listesini tek bir stringe dönüştürür.

    Args:
        docs (list): Her birinin 'page_content' özelliği olan belge nesnelerinin listesi.

    Returns:
        str: Her belgenin sayfa içeriğini içeren, çift satır sonlarıyla ayrılmış tek bir string."""
    return "\n\n".join(doc.page_content for doc in docs)

def add_to_db(uploaded_files):
    """Yüklenen PDF dosyalarını işler ve veritabanına ekler.

    Bu fonksiyon herhangi bir dosya yüklenip yüklenmediğini kontrol eder. Dosyalar yüklendiyse,
    her dosyayı geçici bir konuma kaydeder, PDF yükleyici kullanarak içeriği işler ve
    içeriği daha küçük parçalara böler. Her parça, meta verileriyle birlikte veritabanına eklenir.
    Geçici dosyalar işlendikten sonra kaldırılır.

    Args:
        uploaded_files (list): İşlenecek yüklenen dosya nesnelerinin listesi.

    Returns:
        None"""
    # Dosyaların yüklenip yüklenmediğini kontrol et
    if not uploaded_files:
        st.error("Dosya yüklenmedi!")
        return

    for uploaded_file in uploaded_files:
        # Yüklenen dosyayı geçici bir yola kaydet
        temp_file_path = os.path.join("./temp", uploaded_file.name)
        os.makedirs(os.path.dirname(temp_file_path), exist_ok=True)

        with open(temp_file_path, "wb") as temp_file:
            temp_file.write(uploaded_file.getbuffer())

        # Dosyayı PyPDFLoader kullanarak yükle
        loader = PyPDFLoader(temp_file_path)
        data = loader.load()

        # Meta verileri ve içeriği sakla
        doc_metadata = [data[i].metadata for i in range(len(data))]
        doc_content = [data[i].page_content for i in range(len(data))]

        # Belgeleri daha küçük parçalara böl
        st_text_splitter = SentenceTransformersTokenTextSplitter(
            model_name="sentence-transformers/all-mpnet-base-v2",
            chunk_size=100,
            chunk_overlap=50
        )
        st_chunks = st_text_splitter.create_documents(doc_content, doc_metadata)

        # Parçaları veritabanına ekle
        db.add_documents(st_chunks)

        # İşleme sonrası geçici dosyayı kaldır
        os.remove(temp_file_path)

def run_rag_chain(query):
    """Bir sorguyu Retrieval-Augmented Generation (RAG) zinciri kullanarak işler.

    Bu fonksiyon, verilen bir sorguyu yanıtlamak için bir RAG zinciri kullanır. Benzerlik araması
    kullanarak ilgili bağlamı alır ve ardından bu bağlama dayalı olarak bir sohbet modeli kullanarak
    bir yanıt oluşturur. Sohbet modeli, farmasötik bilimlerde uzmanlaşmış bir istem şablonu ile
    önceden yapılandırılmıştır.

    Args:
        query (str): Yanıtlanması gereken kullanıcının sorusu.

    Returns:
        str: Alınan bağlama dayalı olarak sohbet modeli tarafından oluşturulan bir yanıt."""
    # Bir Retriever Nesnesi oluştur ve Benzerlik Araması uygula
    retriever = db.as_retriever(search_type="similarity", search_kwargs={'k': 5})

    # Bir Sohbet İstem Şablonu başlat
    PROMPT_TEMPLATE = """
    Sen farmasötik bilimlerde uzmanlaşmış, yüksek bilgiye sahip bir asistansın. 
    Soruyu yalnızca aşağıdaki bağlama dayanarak yanıtla:
    {context}

    Soruyu yukarıdaki bağlama dayanarak yanıtla:
    {question}

    Kullanıcının sorusunu doğru ve özlü bir şekilde yanıtlamak için verilen bağlamı kullan.
    Yanıtlarını haklı çıkarma.
    BAĞLAM BİLGİSİNDE belirtilmeyen bilgileri verme.
    "bağlama göre" veya "bağlamda belirtildiği gibi" veya benzeri ifadeler kullanma.
    """

    prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    # Bir Üretici (yani Sohbet Modeli) başlat
    chat_model = ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        api_key=st.session_state.get("gemini_api_key"),
        temperature=1
    )

    # Bir Çıktı Ayrıştırıcı başlat
    output_parser = StrOutputParser()

    # RAG Zinciri
    rag_chain = {"context": retriever | format_docs, "question": RunnablePassthrough()} | prompt_template | chat_model | output_parser

    # Zinciri Çağır
    response = rag_chain.invoke(query)

    return response

def main():
    """PharmaQuery uygulama arayüzünü başlatır ve yönetir.

    Bu fonksiyon, PharmaQuery, bir Farmasötik İçgörü Alma Sistemi için Streamlit uygulama
    arayüzünü kurar. Kullanıcılar farmasötik endüstrisiyle ilgili sorgular girebilir,
    araştırma belgelerini yükleyebilir ve gelişmiş işlevsellik için API anahtarlarını
    yönetebilir.

    Ana özellikler şunları içerir:
    - Kullanıcıların farmasötik endüstrisi hakkında sorgu sorabilecekleri sorgu giriş alanı.
    - Sorguyu işlemek ve alınan içgörüleri görüntülemek için gönder düğmesi.
    - API anahtarı girişi ve yönetimi için kenar çubuğu.
    - Sorgu yanıtlarını geliştirmek için veritabanına araştırma belgeleri eklemek üzere dosya yükleyici.

    Args:
        None

    Returns:
        None"""
    st.set_page_config(page_title="PharmaQuery", page_icon=":microscope:")
    st.header("Farmasötik İçgörü Alma Sistemi")

    query = st.text_area(
        ":bulb: Farmasötik Endüstrisi hakkında sorgunuzu girin:",
        placeholder="örn., İlaç keşfinde yapay zeka uygulamaları nelerdir?"
    )

    if st.button("Gönder"):
        if not query:
            st.warning("Lütfen bir soru sorun")
        
        else:
            with st.spinner("Düşünüyor..."):
                result = run_rag_chain(query=query)
                st.write(result)

    with st.sidebar:
        st.title("API Anahtarları")
        gemini_api_key = st.text_input("Gemini API anahtarınızı girin:", type="password")

        if st.button("Gir"):
            if gemini_api_key:
                st.session_state.gemini_api_key = gemini_api_key
                st.success("API anahtarı kaydedildi!")

            else:
                st.warning("Devam etmek için lütfen Gemini API anahtarınızı girin.")
    
    with st.sidebar:
        st.markdown("---")
        pdf_docs = st.file_uploader("Farmasötik Bilimlerle ilgili araştırma belgelerinizi yükleyin (İsteğe bağlı) :memo:",
                                    type=["pdf"],
                                    accept_multiple_files=True
        )
        
        if st.button("Gönder ve İşle"):
            if not pdf_docs:
                st.warning("Lütfen dosyayı yükleyin")

            else:
                with st.spinner("Belgeleriniz işleniyor..."):
                    add_to_db(pdf_docs)
                    st.success(":file_folder: Belgeler başarıyla veritabanına eklendi!")

    # Kenar Çubuğu Altbilgisi
    st.sidebar.write("❤️ ile [Charan](https://www.linkedin.com/in/codewithcharan/) tarafından oluşturuldu")
             
if __name__ == "__main__":
    main()