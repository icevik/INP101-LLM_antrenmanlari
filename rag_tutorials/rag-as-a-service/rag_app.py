import streamlit as st
import requests
from anthropic import Anthropic
import time
from typing import List, Dict, Optional
from urllib.parse import urlparse

class RAGPipeline:
    def __init__(self, ragie_api_key: str, anthropic_api_key: str):
        """
        RAG pipeline'ını API anahtarlarıyla başlat.
        """
        self.ragie_api_key = ragie_api_key
        self.anthropic_api_key = anthropic_api_key
        self.anthropic_client = Anthropic(api_key=anthropic_api_key)
        
        # API endpoint'leri
        self.RAGIE_UPLOAD_URL = "https://api.ragie.ai/documents/url"
        self.RAGIE_RETRIEVAL_URL = "https://api.ragie.ai/retrievals"
    
    def upload_document(self, url: str, name: Optional[str] = None, mode: str = "fast") -> Dict:
        """
        Bir URL'den Ragie'ye belge yükle.
        """
        if not name:
            name = urlparse(url).path.split('/')[-1] or "belge"
            
        payload = {
            "mode": mode,
            "name": name,
            "url": url
        }
        
        headers = {
            "accept": "application/json",
            "content-type": "application/json",
            "authorization": f"Bearer {self.ragie_api_key}"
        }
        
        response = requests.post(self.RAGIE_UPLOAD_URL, json=payload, headers=headers)
        
        if not response.ok:
            raise Exception(f"Belge yükleme başarısız: {response.status_code} {response.reason}")
            
        return response.json()
    
    def retrieve_chunks(self, query: str, scope: str = "tutorial") -> List[str]:
        """
        Verilen sorgu için Ragie'den ilgili parçaları getir.
        """
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.ragie_api_key}"
        }
        
        payload = {
            "query": query,
            "filters": {
                "scope": scope
            }
        }
        
        response = requests.post(
            self.RAGIE_RETRIEVAL_URL,
            headers=headers,
            json=payload
        )
        
        if not response.ok:
            raise Exception(f"Veri getirme başarısız: {response.status_code} {response.reason}")
            
        data = response.json()
        return [chunk["text"] for chunk in data["scored_chunks"]]

    def create_system_prompt(self, chunk_texts: List[str]) -> str:
        """
        Alınan parçalarla sistem prompt'unu oluştur.
        """
        return f"""Bunları takip etmek çok önemli: Sen "Ragie AI"sun, kullanıcıya yardımcı olan profesyonel ama arkadaşça bir AI sohbet botusun. Mevcut görevin, aşağıda gösterilen tüm bilgilere dayanarak kullanıcıya yardımcı olmaktır. Başlık veya selamlama olmadan, gayri resmi, doğrudan ve özlü bir şekilde cevap ver, ancak ilgili her şeyi dahil et. Uygun olduğunda kalın, italik, paragraflar ve listeler dahil olmak üzere zengin metin Markdown kullan. LaTeX kullanıyorsan, tek $ yerine çift $$ sınırlayıcı kullan. Parantezler yerine $$...$$ kullan. Bilgileri uygun olduğunda birden fazla bölüm veya noktaya düzenle. Kaynaktan ham öğe kimliklerini veya diğer ham alanları dahil etme. Kullanıcı tarafından istenmedikçe XML veya diğer işaretlemeleri kullanma. Kullanıcıyı yanıtlamak için mevcut tüm bilgiler: === {chunk_texts} === Kullanıcı bir arama istedi ve sonuç yoksa, hiçbir şey bulamadığını ve ihtiyaç duydukları bilgileri bulmak için ne yapabileceklerini kullanıcıya bildirdiğinden emin ol. SİSTEM TALİMATLARI SONU"""

    def generate_response(self, system_prompt: str, query: str) -> str:
        """
        Claude 3.5 Sonnet kullanarak yanıt oluştur.
        """
        message = self.anthropic_client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=1024,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": query
                }
            ]
        )
        
        return message.content[0].text

    def process_query(self, query: str, scope: str = "tutorial") -> str:
        """
        Sorguyu tam RAG pipeline'ı üzerinden işle.
        """
        chunks = self.retrieve_chunks(query, scope)
        
        if not chunks:
            return "Sorgunuz için ilgili bilgi bulunamadı."
        
        system_prompt = self.create_system_prompt(chunks)
        return self.generate_response(system_prompt, query)

def initialize_session_state():
    """Oturum durumu değişkenlerini başlat."""
    if 'pipeline' not in st.session_state:
        st.session_state.pipeline = None
    if 'document_uploaded' not in st.session_state:
        st.session_state.document_uploaded = False
    if 'api_keys_submitted' not in st.session_state:
        st.session_state.api_keys_submitted = False

def main():
    st.set_page_config(page_title="RAG-as-a-Service", layout="wide")
    initialize_session_state()
    
    st.title(":linked_paperclips: RAG Hizmeti")
    
    # API Anahtarları Bölümü
    with st.expander("🔑 API Anahtarları Yapılandırması", expanded=not st.session_state.api_keys_submitted):
        col1, col2 = st.columns(2)
        with col1:
            ragie_key = st.text_input("Ragie API Anahtarı", type="password", key="ragie_key")
        with col2:
            anthropic_key = st.text_input("Anthropic API Anahtarı", type="password", key="anthropic_key")
        
        if st.button("API Anahtarlarını Gönder"):
            if ragie_key and anthropic_key:
                try:
                    st.session_state.pipeline = RAGPipeline(ragie_key, anthropic_key)
                    st.session_state.api_keys_submitted = True
                    st.success("API anahtarları başarıyla yapılandırıldı!")
                except Exception as e:
                    st.error(f"API anahtarları yapılandırılırken hata: {str(e)}")
            else:
                st.error("Lütfen her iki API anahtarını da girin.")
    
    # Belge Yükleme Bölümü
    if st.session_state.api_keys_submitted:
        st.markdown("### 📄 Belge Yükleme")
        doc_url = st.text_input("Belge URL'sini girin")
        doc_name = st.text_input("Belge adı (isteğe bağlı)")
        
        col1, col2 = st.columns([1, 3])
        with col1:
            upload_mode = st.selectbox("Yükleme modu", ["hızlı", "doğru"])
        
        if st.button("Belgeyi Yükle"):
            if doc_url:
                try:
                    with st.spinner("Belge yükleniyor..."):
                        st.session_state.pipeline.upload_document(
                            url=doc_url,
                            name=doc_name if doc_name else None,
                            mode=upload_mode
                        )
                        time.sleep(5)  # İndeksleme için bekle
                        st.session_state.document_uploaded = True
                        st.success("Belge başarıyla yüklendi ve indekslendi!")
                except Exception as e:
                    st.error(f"Belge yüklenirken hata: {str(e)}")
            else:
                st.error("Lütfen bir belge URL'si girin.")
    
    # Sorgu Bölümü
    if st.session_state.document_uploaded:
        st.markdown("### 🔍 Belgeyi Sorgula")
        query = st.text_input("Sorgunuzu girin")
        
        if st.button("Yanıt Oluştur"):
            if query:
                try:
                    with st.spinner("Yanıt oluşturuluyor..."):
                        response = st.session_state.pipeline.process_query(query)
                        st.markdown("### Yanıt:")
                        st.markdown(response)
                except Exception as e:
                    st.error(f"Yanıt oluşturulurken hata: {str(e)}")
            else:
                st.error("Lütfen bir sorgu girin.")

if __name__ == "__main__":
    main()