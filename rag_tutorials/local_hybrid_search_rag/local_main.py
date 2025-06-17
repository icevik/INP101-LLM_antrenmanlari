import os
import logging
import streamlit as st
from raglite import RAGLiteConfig, insert_document, hybrid_search, retrieve_chunks, rerank_chunks, rag
from rerankers import Reranker
from typing import List, Dict, Any
from pathlib import Path
import time
import warnings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
warnings.filterwarnings("ignore", message=".*torch.classes.*")

RAG_SYSTEM_PROMPT = """
Sen yardımsever ve bilgili bir asistansın. Kullanıcının sorusunu yalnızca aşağıdaki bağlamı kullanarak yanıtla.
Yanıt verirken, bağlamın varlığına doğrudan veya dolaylı olarak atıfta bulunmamalısın.
Bunun yerine, bağlamın içeriğini sanki tamamen çalışma belleğinin bir parçasıymış gibi ele almalısın.
""".strip()

def initialize_config(settings: Dict[str, Any]) -> RAGLiteConfig:
    """Verilen ayarlara göre bir RAGLiteConfig nesnesini başlatır ve döndürür.

    Bu fonksiyon, `settings` sözlüğünde belirtilen veritabanı URL'si, 
    dil modeli yolu ve gömme modeli yolunu kullanarak bir RAGLiteConfig nesnesi oluşturur.
    Yapılandırma, gömme normalizasyonu ve 
    parça boyutu için varsayılan seçenekleri içerir. Ayrıca, önceden tanımlanmış bir modelle bir yeniden sıralayıcı başlatılır.

    Args:
        settings (Dict[str, Any]): Yapılandırma parametrelerini içeren bir sözlük. 
        Beklenen anahtarlar 'DBUrl', 'LLMPath' ve 'EmbedderPath'dir.

    Returns:
        RAGLiteConfig: RAGLite için başlatılmış bir yapılandırma nesnesi.

    Raises:
        ValueError: Yapılandırma sürecinde bir hata olursa, örneğin 
        ayarlar sözlüğünde eksik anahtarlar veya geçersiz değerler."""
    try:
        return RAGLiteConfig(
            db_url=settings["DBUrl"],
            llm=f"llama-cpp-python/{settings['LLMPath']}",
            embedder=f"llama-cpp-python/{settings['EmbedderPath']}",
            embedder_normalize=True,
            chunk_max_size=512,
            reranker=Reranker("ms-marco-MiniLM-L-12-v2", model_type="flashrank")
        )
    except Exception as e:
        raise ValueError(f"Yapılandırma hatası: {e}")

def process_document(file_path: str) -> bool:
    """Belirtilen dosya yolundaki belgeyi işler ve sisteme ekler.

    Bu fonksiyon, belirtilen dosya yolundaki belgeyi, oturum durumunda saklanan önceden tanımlanmış bir yapılandırma kullanarak
    bir sisteme eklemeye çalışır. İşlem başarısız olursa bir hata günlüğe kaydeder.

    Args:
        file_path (str): İşlenmesi gereken belge dosyasının yolu.

    Returns:
        bool: Belge başarıyla işlenirse True; bir hata oluşursa False."""
    try:
        if not st.session_state.get('my_config'):
            raise ValueError("Yapılandırma başlatılmadı")
        insert_document(Path(file_path), config=st.session_state.my_config)
        return True
    except Exception as e:
        logger.error(f"Belge işleme hatası: {str(e)}")
        return False

def perform_search(query: str) -> List[dict]:
    """Hibrit arama yapar ve yeniden sıralanmış sonuçları döndürür.

    Bu fonksiyon, verilen sorgu kullanarak hibrit arama yapar ve
    ilgili parçaları almayı ve yeniden sıralamayı dener. Yeniden sıralanmış arama sonuçlarını içeren bir liste döndürür.

    Args:
        query (str): Arama sorgusu dizesi.

    Returns:
        List[dict]: Yeniden sıralanmış arama sonuçlarını içeren sözlüklerin bir listesi.
        Sonuç bulunamazsa veya bir hata oluşursa boş bir liste döndürür."""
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
        system_prompt = """Sen yardımcı bir yapay zeka asistansın. Bir şeyi bilmediğinde, 
        bunu dürüstçe belirt. Net, özlü ve doğru yanıtlar ver."""
        
        response_stream = rag(
            prompt=query,
            system_prompt=system_prompt,
            search=None,
            messages=[],
            max_tokens=1024,
            temperature=0.7,
            config=st.session_state.my_config
        )
        
        full_response = ""
        for chunk in response_stream:
            full_response += chunk
        
        if not full_response.strip():
            return "Üzgünüm, bir yanıt oluşturamadım. Lütfen sorunuzu yeniden ifade edin."
            
        return full_response
        
    except Exception as e:
        logger.error(f"Yedekleme hatası: {str(e)}")
        return "Üzgünüm, isteğinizi işlerken bir hata oluştu. Lütfen tekrar deneyin."

def main():
    st.set_page_config(page_title="Yerel LLM Destekli Hibrit Arama-RAG Asistanı", layout="wide")
    
    for state_var in ['chat_history', 'documents_loaded', 'my_config']:
        if state_var not in st.session_state:
            st.session_state[state_var] = [] if state_var == 'chat_history' else False if state_var == 'documents_loaded' else None

    with st.sidebar:
        st.title("Yapılandırma")
        
        llm_path = st.text_input(
            "LLM Model Yolu", 
            value=st.session_state.get('llm_path', ''),
            placeholder="TheBloke/Llama-2-7B-Chat-GGUF/llama-2-7b-chat.Q4_K_M.gguf@4096",
            help="GGUF formatındaki yerel LLM modelinizin yolu"
        )
        
        embedder_path = st.text_input(
            "Gömme Modeli Yolu",
            value=st.session_state.get('embedder_path', ''),
            placeholder="lm-kit/bge-m3-gguf/bge-m3-Q4_K_M.gguf@1024",
            help="GGUF formatındaki yerel gömme modelinizin yolu"
        )
        
        db_url = st.text_input(
            "Veritabanı URL'si",
            value=st.session_state.get('db_url', ''),
            placeholder="postgresql://user:pass@host:port/db",
            help="Veritabanı bağlantı URL'si"
        )
        
        if st.button("Yapılandırmayı Kaydet"):
            try:
                if not all([llm_path, embedder_path, db_url]):
                    st.error("Tüm alanlar gereklidir!")
                    return
                
                settings = {
                    "LLMPath": llm_path,
                    "EmbedderPath": embedder_path,
                    "DBUrl": db_url
                }
                
                st.session_state.my_config = initialize_config(settings)
                st.success("Yapılandırma başarıyla kaydedildi!")
                
            except Exception as e:
                st.error(f"Yapılandırma hatası: {str(e)}")

    st.title("🖥️ Hibrit Arama-RAG ile Yerel RAG Uygulaması")

    if st.session_state.my_config:
        uploaded_files = st.file_uploader(
            "PDF belgelerini yükle",
            type=["pdf"],
            accept_multiple_files=True,
            key="pdf_uploader"
        )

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
                        logger.info("İlgili belge bulunamadı. Yerel LLM'e geri dönülüyor.")
                        with st.spinner("Genel bilgi kullanılarak yanıt veriliyor..."):
                            full_response = handle_fallback(user_input)
                            if full_response.startswith("Üzgünüm"):
                                st.warning("İlgili belge bulunamadı ve yedekleme başarısız oldu.")
                            else:
                                st.info("Genel bilgiden yanıt veriliyor.")
                    else:
                        formatted_messages = [
                            {"role": "user" if i % 2 == 0 else "assistant", "content": msg}
                            for i, msg in enumerate([m for pair in st.session_state.chat_history for m in pair])
                            if msg
                        ]
                        
                        response_stream = rag(
                            prompt=user_input,
                            system_prompt=RAG_SYSTEM_PROMPT,
                            search=hybrid_search,
                            messages=formatted_messages,
                            max_contexts=5,
                            config=st.session_state.my_config
                        )
                        
                        full_response = ""
                        for chunk in response_stream:
                            full_response += chunk
                            message_placeholder.markdown(full_response + "▌")
                    
                    message_placeholder.markdown(full_response)
                    st.session_state.chat_history.append((user_input, full_response))
                    
                except Exception as e:
                    logger.error(f"Hata: {str(e)}")
                    st.error(f"Hata: {str(e)}")
    else:
        st.info(
            "Lütfen model yollarınızı yapılandırın ve başlamak için belgeler yükleyin."
            if not st.session_state.my_config
            else "Başlamak için lütfen bazı belgeler yükleyin."
        )

if __name__ == "__main__":
    main()
