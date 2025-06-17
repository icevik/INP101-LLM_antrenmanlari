import streamlit as st
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import ChatOllama

st.title("Web Sayfası ile Sohbet 🌐")
st.caption("Bu uygulama, yerel llama3 ve RAG kullanarak bir web sayfası ile sohbet etmenizi sağlar")

# Kullanıcıdan web sayfası URL'sini al
webpage_url = st.text_input("Web Sayfası URL'sini Girin", type="default")
# Ollama'ya bağlan
ollama_endpoint = "http://127.0.0.1:11434"
ollama_model = "llama3.1"
ollama = ChatOllama(model=ollama_model, base_url=ollama_endpoint)

if webpage_url:
    # 1. Veriyi yükle
    loader = WebBaseLoader(webpage_url)
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=10)
    splits = text_splitter.split_documents(docs)

    # 2. Ollama embeddings ve vektör deposu oluştur
    embeddings = OllamaEmbeddings(model=ollama_model, base_url=ollama_endpoint)
    vectorstore = Chroma.from_documents(documents=splits, embedding=embeddings)

    # 3. Ollama Llama3 modelini çağır
    def ollama_llm(question, context):
        """Ollama Llama3 modelini kullanarak bir soruya yanıt üretir.

    Bu fonksiyon, bir soru ve bağlamını alır, bunları bir prompt formatına dönüştürür 
    ve Ollama Llama3 modelini çağırarak bir yanıt üretir.

    Args:
        question (str): Model tarafından yanıtlanacak soru.
        context (str): Soruyla ilgili bağlam veya ek bilgi.

    Returns:
        str: Ollama Llama3 modeli tarafından üretilen yanıt, başındaki ve sonundaki boşluklar temizlenmiş."""
        formatted_prompt = f"Soru: {question}\n\nBağlam: {context}"
        response = ollama.invoke([('human', formatted_prompt)])
        return response.content.strip()

    # 4. RAG Kurulumu
    retriever = vectorstore.as_retriever()

    def combine_docs(docs):
        """Birden fazla belge nesnesinin içeriğini tek bir dizeye birleştirir.

    Args:
        docs (list): Her birinin 'page_content' özelliği olan belge nesnelerinin listesi.

    Returns:
        str: Tüm belge nesnelerinin 'page_content' özelliklerinin birleştirilmiş hali,
        iki yeni satır karakteriyle ayrılmış."""
        return "\n\n".join(doc.page_content for doc in docs)

    def rag_chain(question):
        """Bir soruyu işleyerek ilgili belgeleri alır ve formatlar, ardından bir dil modeli kullanarak yanıt üretir.

    Args:
        question (str): Yanıtlanması gereken soru veya sorgu.

    Returns:
        str: Alınan ve formatlanan belgelere dayalı olarak dil modeli tarafından üretilen yanıt."""
        retrieved_docs = retriever.invoke(question)
        formatted_context = combine_docs(retrieved_docs)
        return ollama_llm(question, formatted_context)

    st.success(f"{webpage_url} başarıyla yüklendi!")

    # Web sayfası hakkında bir soru sor
    prompt = st.text_input("Web sayfası hakkında herhangi bir soru sorun")

    # Web sayfası ile sohbet et
    if prompt:
        result = rag_chain(prompt)
        st.write(result)
