from typing import Optional, Dict, Any
import streamlit as st
from agno.agent import Agent, RunResponse
from agno.models.openai import OpenAIChat
from agno.models.google import Gemini
from e2b_code_interpreter import Sandbox
import os
from PIL import Image
from io import BytesIO
import base64

def initialize_session_state() -> None:
    if 'openai_key' not in st.session_state:
        st.session_state.openai_key = ''
    if 'gemini_key' not in st.session_state:
        st.session_state.gemini_key = ''
    if 'e2b_key' not in st.session_state:
        st.session_state.e2b_key = ''
    if 'sandbox' not in st.session_state:
        st.session_state.sandbox = None

def setup_sidebar() -> None:
    with st.sidebar:
        st.title("API Yapılandırması")
        st.session_state.openai_key = st.text_input("OpenAI API Anahtarı", 
                                                   value=st.session_state.openai_key,
                                                   type="password")
        st.session_state.gemini_key = st.text_input("Gemini API Anahtarı", 
                                                   value=st.session_state.gemini_key,
                                                   type="password")
        st.session_state.e2b_key = st.text_input("E2B API Anahtarı",
                                                value=st.session_state.e2b_key,
                                                type="password")

def create_agents() -> tuple[Agent, Agent, Agent]:
    vision_agent = Agent(
        model=Gemini(id="gemini-2.0-flash", api_key=st.session_state.gemini_key),
        markdown=True,
    )

    coding_agent = Agent(
        model=OpenAIChat(
            id="o3-mini", 
            api_key=st.session_state.openai_key,
            system_prompt="""Sen uzman bir Python programcısısın. LeetCode benzeri kodlama problemleri alacaksın, 
            bunlar problem açıklamaları, örnek girdiler ve örnekler içerebilir. Görevin:
            1. Problemi dikkatle analiz et ve en iyi olası zaman ve uzay karmaşıklıklarıyla optimize et.
            2. Çözüm için temiz, verimli Python kodu yaz
            3. Uygun dokümantasyon ve tip ipuçları ekle
            4. Kod e2b sandbox ortamında çalıştırılacak
            Lütfen kodunun tam ve kenar durumlarını uygun şekilde ele aldığından emin ol."""
        ),
        markdown=True
    )
    
    execution_agent = Agent(
        model=OpenAIChat(
            id="o3-mini",
            api_key=st.session_state.openai_key,
            system_prompt="""Sen sandbox ortamlarında Python kodu çalıştırma konusunda uzmansın.
            Görevin:
            1. Verilen Python kodunu al
            2. e2b sandbox'ta çalıştır
            3. Sonuçları net bir şekilde formatla ve açıkla
            4. Herhangi bir çalıştırma hatasını zarifçe ele al
            Her zaman uygun hata yönetimi ve net çıktı formatlaması sağla."""
        ),
        markdown=True
    )
    
    return vision_agent, coding_agent, execution_agent

def initialize_sandbox() -> None:
    try:
        if st.session_state.sandbox:
            try:
                st.session_state.sandbox.close()
            except:
                pass
        os.environ['E2B_API_KEY'] = st.session_state.e2b_key
        # 60 saniyelik zaman aşımı ile sandbox'ı başlat
        st.session_state.sandbox = Sandbox(timeout=60)
    except Exception as e:
        st.error(f"Sandbox başlatılamadı: {str(e)}")
        st.session_state.sandbox = None

def run_code_in_sandbox(code: str) -> Dict[str, Any]:
    if not st.session_state.sandbox:
        initialize_sandbox()
    
    execution = st.session_state.sandbox.run_code(code)
    return {
        "logs": execution.logs,
        "files": st.session_state.sandbox.files.list("/")
    }

def process_image_with_gemini(vision_agent: Agent, image: Image) -> str:
    prompt = """Bu görüntüyü analiz et ve gösterilen kodlama problemini veya kod parçasını çıkar. 
    Aşağıdakileri içeren net bir doğal dil açıklaması yap:
    1. Problem açıklaması
    2. Girdi/çıktı örnekleri
    3. Kısıtlamalar veya gereksinimler
    Bunu uygun bir kodlama problemi açıklaması olarak formatla."""
    
    # Görüntüyü geçici bir dosyaya kaydet
    temp_path = "temp_image.png"
    try:
        # Gerekirse RGB'ye dönüştür
        if image.mode != 'RGB':
            image = image.convert('RGB')
        image.save(temp_path, format="PNG")
        
        # Dosyayı oku ve görüntü verisi oluştur
        with open(temp_path, 'rb') as img_file:
            img_bytes = img_file.read()
            
        # Görüntüyü Gemini'ye gönder
        response = vision_agent.run(
            prompt,
            images=[{"filepath": temp_path}]  # İçerik yerine dosya yolu kullan
        )
        return response.content
    except Exception as e:
        st.error(f"Görüntü işlenirken hata: {str(e)}")
        return "Görüntü işlenemedi. Lütfen tekrar deneyin veya metin girişi kullanın."
    finally:
        # Geçici dosyayı temizle
        if os.path.exists(temp_path):
            os.remove(temp_path)

def execute_code_with_agent(execution_agent: Agent, code: str, sandbox: Sandbox) -> str:
    try:
        # Kod çalıştırma için zaman aşımını 30 saniye olarak ayarla
        sandbox.set_timeout(30)
        execution = sandbox.run_code(code)
        
        # Çalıştırma hatalarını ele al
        if execution.error:
            if "TimeoutException" in str(execution.error):
                return "⚠️ Zaman Aşımı: Kod çalıştırmak çok uzun sürdü (>30 saniye). Lütfen çözümünüzü optimize edin veya daha küçük bir girdi deneyin."
            
            error_prompt = f"""Kod çalıştırma bir hatayla sonuçlandı:
            Hata: {execution.error}
            
            Lütfen hatayı analiz et ve neyin yanlış gittiğine dair net bir açıklama sağla."""
            response = execution_agent.run(error_prompt)
            return f"⚠️ Çalıştırma Hatası:\n{response.content}"
        
        # Dosya listesini güvenli bir şekilde al
        try:
            files = sandbox.files.list("/")
        except:
            files = []
        
        prompt = f"""İşte kod çalıştırma sonucu:
        Günlükler: {execution.logs}
        Dosyalar: {str(files)}
        
        Lütfen sonuçları ve herhangi bir çıktıyı net bir şekilde açıkla."""
        
        response = execution_agent.run(prompt)
        return response.content
    except Exception as e:
        # Hata durumunda sandbox'ı yeniden başlat
        try:
            initialize_sandbox()
        except:
            pass
        return f"⚠️ Sandbox Hatası: {str(e)}"

def main() -> None:
    st.title("O3-Mini Kodlama Ajanı")
    
    # Kenar çubuğuna zaman aşımı bilgisi ekle
    initialize_session_state()
    setup_sidebar()
    with st.sidebar:
        st.info("⏱️ Kod çalıştırma zaman aşımı: 30 saniye")
    
    # Tüm gerekli API anahtarlarını kontrol et
    if not (st.session_state.openai_key and 
            st.session_state.gemini_key and 
            st.session_state.e2b_key):
        st.warning("Lütfen kenar çubuğuna tüm gerekli API anahtarlarını girin.")
        return
    
    vision_agent, coding_agent, execution_agent = create_agents()
    
    # Temiz, tek sütunlu düzen
    uploaded_image = st.file_uploader(
        "Kodlama probleminizin görüntüsünü yükleyin (isteğe bağlı)",
        type=['png', 'jpg', 'jpeg']
    )
    
    if uploaded_image:
        st.image(uploaded_image, caption="Yüklenen Görüntü", use_container_width=True)
    
    user_query = st.text_area(
        "Veya kodlama probleminizi buraya yazın:",
        placeholder="Örnek: İki sayının toplamını bulan bir fonksiyon yazın. Örnek girdi/çıktı durumlarını ekleyin.",
        height=100
    )
    
    # İşlem düğmesi
    if st.button("Çözümü Oluştur ve Çalıştır", type="primary"):
        if uploaded_image and not user_query:
            # Görüntüyü Gemini ile işle
            with st.spinner("Görüntü işleniyor..."):
                try:
                    # Yüklenen dosyayı geçici konuma kaydet
                    image = Image.open(uploaded_image)
                    extracted_query = process_image_with_gemini(vision_agent, image)
                    
                    if extracted_query.startswith("Görüntü işlenemedi"):
                        st.error(extracted_query)
                        return
                    
                    st.info("📝 Çıkarılan Problem:")
                    st.write(extracted_query)
                    
                    # Çıkarılan sorguyu kodlama ajanına gönder
                    with st.spinner("Çözüm oluşturuluyor..."):
                        response = coding_agent.run(extracted_query)
                except Exception as e:
                    st.error(f"Görüntü işlenirken hata: {str(e)}")
                    return
                
        elif user_query and not uploaded_image:
            # Doğrudan metin girişi işleme
            with st.spinner("Çözüm oluşturuluyor..."):
                response = coding_agent.run(user_query)
                
        elif user_query and uploaded_image:
            st.error("Lütfen görüntü yükleme VEYA metin girişi kullanın, ikisini birden değil.")
            return
        else:
            st.warning("Lütfen kodlama probleminizin bir görüntüsünü veya metin açıklamasını sağlayın.")
            return
        
        # Çözümü göster ve çalıştır
        if 'response' in locals():
            st.divider()
            st.subheader("💻 Çözüm")
            
            # Markdown yanıtından kodu çıkar
            code_blocks = response.content.split("```python")
            if len(code_blocks) > 1:
                code = code_blocks[1].split("```")[0].strip()
                
                # Kodu göster
                st.code(code, language="python")
                
                # Kodu çalıştırma ajanı ile çalıştır
                with st.spinner("Kod çalıştırılıyor..."):
                    # Her çalıştırma için yeni bir sandbox başlat
                    initialize_sandbox()
                    
                    if st.session_state.sandbox:
                        execution_results = execute_code_with_agent(
                            execution_agent,
                            code,
                            st.session_state.sandbox
                        )
                        
                        # Çalıştırma sonuçlarını göster
                        st.divider()
                        st.subheader("🚀 Çalıştırma Sonuçları")
                        st.markdown(execution_results)
                        
                        # Varsa dosyaları göstermeyi dene
                        try:
                            files = st.session_state.sandbox.files.list("/")
                            if files:
                                st.markdown("📁 **Oluşturulan Dosyalar:**")
                                st.json(files)
                        except:
                            pass

if __name__ == "__main__":
    main()
