import os
import logging
import streamlit as st
from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, rag
from rerankers import Reranker
from typing import List
from pathlib import Path
import anthropic
import time
import warnings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
warnings.filterwarnings("ignore", message=".*torch.classes.*")

RAG_SYSTEM_PROMPT = """
Sen dost canlısı ve bilgili bir asistan olarak tam ve içgörülü cevaplar verirsin.
Kullanıcının sorusunu yalnızca aşağıdaki bağlamı kullanarak cevapla.
Yanıt verirken, bağlamın varlığına doğrudan veya dolaylı olarak atıfta bulunmamalısın.
Bunun yerine, bağlamı sanki içeriği tamamen çalışma belleğinin bir parçasıymış gibi ele almalısın.
""".strip()

def initialize_config(openai_key: str, anthropic_key: str, cohere_key: str, db_url: str) -> RAGLiteConfig:
    """Belirtilen API anahtarları ve veritabanı URL'si ile bir RAGLiteConfig nesnesini başlatır ve döndürür.

    Bu fonksiyon, sağlanan API anahtarlarını ortam değişkenlerinde ayarlar ve 
    belirtilen veritabanı URL'si ve dil modeli, gömme ve yeniden sıralama için 
    önceden tanımlanmış ayarlarla yapılandırılmış bir RAGLiteConfig nesnesi döndürür.

    Args:
        openai_key (str): OpenAI hizmetleri için API anahtarı.
        anthropic_key (str): Anthropic hizmetleri için API anahtarı.
        cohere_key (str): Cohere hizmetleri için API anahtarı.
        db_url (str): İstenen veri kaynağına bağlanmak için veritabanı URL'si.

    Returns:
        RAGLiteConfig: Belirtilen parametrelerle başlatılmış bir yapılandırma nesnesi.

    Raises:
        ValueError: Yapılandırma kurulurken bir sorun olursa, ayrıntılarla birlikte bir hata yükseltilir."""
    try:
        os.environ["OPENAI_API_KEY"] = openai_key
        os.environ["ANTHROPIC_API_KEY"] = anthropic_key
        os.environ["COHERE_API_KEY"] = cohere_key
        
        return RAGLiteConfig(
            db_url=db_url,
            llm="claude-3-opus-20240229",
            embedder="text-embedding-3-large",
            embedder_normalize=True,
            chunk_max_size=2000,
            embedder_sentence_window_size=2,
            reranker=Reranker("cohere", api_key=cohere_key, lang="tr")
        )
    except Exception as e:
        raise ValueError(f"Yapılandırma hatası: {e}")

def process_document(file_path: str) -> bool:
    """Bir belgeyi, belirli bir yapılandırma ile bir sisteme ekleyerek işler.

    Bu fonksiyon, oturum durumunda bir yapılandırmanın başlatılıp başlatılmadığını kontrol eder.
    Yapılandırma mevcutsa, bu yapılandırmayı kullanarak belirtilen dosya yolundaki belgeyi 
    eklemeye çalışır.

    Args:
        file_path (str): İşlenecek belgenin yolu.

    Returns:
        bool: Belge başarıyla işlendiyse True; aksi takdirde False."""
    try:
        if not st.session_state.get('my_config'):
            raise ValueError("Yapılandırma başlatılmadı")
        insert_document(Path(file_path), config=st.session_state.my_config)
        return True
    except Exception as e:
        logger.error(f"Belge işleme hatası: {str(e)}")
        return False

def perform_search(query: str) -> List[dict]:
    """Hibrit bir arama gerçekleştirir ve sorguya göre sıralanmış parçaların bir listesini döndürür.

    Bu fonksiyon, hibrit arama yöntemini kullanarak bir arama gerçekleştirir, ilgili 
    parçaları alır ve sorguya göre yeniden sıralar. İşlem sırasında oluşan herhangi bir 
    istisnayı ele alır ve hataları günlüğe kaydeder.

    Args:
        query (str): Arama sorgusu dizesi.

    Returns:
        List[dict]: Sıralanmış parçaları temsil eden sözlüklerin bir listesi. Sonuç 
        bulunamazsa veya bir hata oluşursa boş bir liste döndürür."""
    try:
        chunk_ids, scores = hybrid_search(query, num_results=10, config=st.session_state.my_config)
        if not chunk_ids:
            return []
        chunks = retrieve_chunks(chunk_ids, config=st.session_state.my_config)
        return rerank_chunks(query, chunks, config=st.session_state.my_config)
    except Exception as e:
        logger.error(f"Arama hatası: {str(e)}")
        return []

def handle_fallback(query: str) -> str:
    try:
        client = anthropic.Anthropic(api_key=st.session_state.user_env["ANTHROPIC_API_KEY"])
        system_prompt = """Sen yardımcı bir yapay zeka asistanısın. Bir şeyi bilmediğinde, 
        bunu dürüstçe belirt. Net, özlü ve doğru yanıtlar ver. Soru belirli bir belgeyle 
        ilgili değilse, genel bilgini kullanarak cevap ver."""
        
        message = client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=1024,
            system=system_prompt,
            messages=[{"role": "user", "content": query}],
            temperature=0.7
        )
        return message.content[0].text
    except Exception as e:
        logger.error(f"Yedek hata: {str(e)}")
        st.error(f"Yedek hata: {str(e)}")  # Hatayı kullanıcı arayüzünde göster
        return "Üzgünüm, isteğinizi işlerken bir hata oluştu. Lütfen tekrar deneyin."

def main():
    st.set_page_config(page_title="LLM Destekli Hibrit Arama-RAG Asistanı", layout="wide")
    
    for state_var in ['chat_history', 'documents_loaded', 'my_config', 'user_env']:
        if state_var not in st.session_state:
            st.session_state[state_var] = [] if state_var == 'chat_history' else False if state_var == 'documents_loaded' else None if state_var == 'my_config' else {}

    with st.sidebar:
        st.title("Yapılandırma")
        openai_key = st.text_input("OpenAI API Anahtarı", value=st.session_state.get('openai_key', ''), type="password", placeholder="sk-...")
        anthropic_key = st.text_input("Anthropic API Anahtarı", value=st.session_state.get('anthropic_key', ''), type="password", placeholder="sk-ant-...")
        cohere_key = st.text_input("Cohere API Anahtarı", value=st.session_state.get('cohere_key', ''), type="password", placeholder="Cohere anahtarını girin")
        db_url = st.text_input("Veritabanı URL'si", value=st.session_state.get('db_url', 'sqlite:///raglite.sqlite'), placeholder="sqlite:///raglite.sqlite")
        
        if st.button("Yapılandırmayı Kaydet"):
            try:
                if not all([openai_key, anthropic_key, cohere_key, db_url]):
                    st.error("Tüm alanlar gereklidir!")
                    return
                
                for key, value in {'openai_key': openai_key, 'anthropic_key': anthropic_key, 'cohere_key': cohere_key, 'db_url': db_url}.items():
                    st.session_state[key] = value
                
                st.session_state.my_config = initialize_config(openai_key=openai_key, anthropic_key=anthropic_key, cohere_key=cohere_key, db_url=db_url)
                st.session_state.user_env = {"ANTHROPIC_API_KEY": anthropic_key}
                st.success("Yapılandırma başarıyla kaydedildi!")
            except Exception as e:
                st.error(f"Yapılandırma hatası: {str(e)}")

    st.title("👀 Hibrit Arama-RAG Uygulaması")

    if st.session_state.my_config:
        uploaded_files = st.file_uploader("PDF belgelerini yükle", type=["pdf"], accept_multiple_files=True, key="pdf_uploader")

        if uploaded_files:
            success = False
            for uploaded_file in uploaded_files:
                with st.spinner(f"{uploaded_file.name} işleniyor..."):
                    temp_path = f"temp_{uploaded_file.name}"
                    with open(temp_path, "wb") as f:
                        f.write(uploaded_file.getvalue())
                    
                    if process_document(temp_path):
                        st.success(f"Başarıyla işlendi: {uploaded_file.name}")
                        success = True
                    else:
                        st.error(f"İşleme başarısız: {uploaded_file.name}")
                    os.remove(temp_path)
            
            if success:
                st.session_state.documents_loaded = True
                st.success("Belgeler hazır! Artık onlar hakkında sorular sorabilirsiniz.")

    if st.session_state.documents_loaded:
        for msg in st.session_state.chat_history:
            with st.chat_message("user"): st.write(msg[0])
            with st.chat_message("assistant"): st.write(msg[1])

        user_input = st.chat_input("Belgeler hakkında bir soru sorun...")
        if user_input:
            with st.chat_message("user"): st.write(user_input)
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                try:
                    reranked_chunks = perform_search(query=user_input)
                    if not reranked_chunks or len(reranked_chunks) == 0:
                        logger.info("İlgili belge bulunamadı. Claude'a geri dönülüyor.")
                        st.info("İlgili belge bulunamadı. Genel bilgi kullanılarak yanıt veriliyor.")
                        full_response = handle_fallback(user_input)
                    else:
                        formatted_messages = [{"role": "user" if i % 2 == 0 else "assistant", "content": msg}
                                           for i, msg in enumerate([m for pair in st.session_state.chat_history for m in pair]) if msg]
                        
                        response_stream = rag(prompt=user_input, 
                                           system_prompt=RAG_SYSTEM_PROMPT,
                                           search=hybrid_search, 
                                           messages=formatted_messages,
                                           max_contexts=5, 
                                           config=st.session_state.my_config)
                        
                        full_response = ""
                        for chunk in response_stream:
                            full_response += chunk
                            message_placeholder.markdown(full_response + "▌")
                    
                    message_placeholder.markdown(full_response)
                    st.session_state.chat_history.append((user_input, full_response))
                except Exception as e:
                    st.error(f"Hata: {str(e)}")
    else:
        st.info("Başlamak için lütfen API anahtarlarınızı yapılandırın ve belgeleri yükleyin." if not st.session_state.my_config else "Başlamak için lütfen bazı belgeler yükleyin.")

if __name__ == "__main__":
    main()