import os
from PIL import Image as PILImage
from agno.agent import Agent
from agno.models.google import Gemini
import streamlit as st
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.media import Image as AgnoImage

if "GOOGLE_API_KEY" not in st.session_state:
    st.session_state.GOOGLE_API_KEY = None

with st.sidebar:
    st.title("ℹ️ Yapılandırma")
    
    if not st.session_state.GOOGLE_API_KEY:
        api_key = st.text_input(
            "Google API Anahtarınızı Girin:",
            type="password"
        )
        st.caption(
            "API anahtarınızı [Google AI Studio]"
            "(https://aistudio.google.com/apikey) 🔑 adresinden alabilirsiniz."
        )
        if api_key:
            st.session_state.GOOGLE_API_KEY = api_key
            st.success("API Anahtarı kaydedildi!")
            st.rerun()
    else:
        st.success("API Anahtarı yapılandırıldı")
        if st.button("🔄 API Anahtarını Sıfırla"):
            st.session_state.GOOGLE_API_KEY = None
            st.rerun()
    
    st.info(
        "Bu araç, gelişmiş bilgisayarlı görü ve radyolojik uzmanlık kullanarak "
        "tıbbi görüntüleme verilerinin AI destekli analizini sağlar."
    )
    st.warning(
        "⚠UYARI: Bu araç yalnızca eğitim ve bilgilendirme amaçlıdır. "
        "Tüm analizler, nitelikli sağlık profesyonelleri tarafından gözden geçirilmelidir. "
        "Tıbbi kararlarınızı yalnızca bu analize dayanarak vermeyin."
    )

medical_agent = Agent(
    model=Gemini(
        id="gemini-2.0-flash",
        api_key=st.session_state.GOOGLE_API_KEY
    ),
    tools=[DuckDuckGoTools()],
    markdown=True
) if st.session_state.GOOGLE_API_KEY else None

if not medical_agent:
    st.warning("Devam etmek için lütfen kenar çubuğundan API anahtarınızı yapılandırın")

# Tıbbi Analiz Sorgusu
query = """
Siz, radyoloji ve tanısal görüntüleme konusunda kapsamlı bilgiye sahip, yüksek becerili bir tıbbi görüntüleme uzmanısınız. Hastanın tıbbi görüntüsünü analiz edin ve yanıtınızı aşağıdaki şekilde yapılandırın:

### 1. Görüntü Türü ve Bölge
- Görüntüleme modalitesini belirtin (X-ray/MRI/CT/Ultrasound vb.)
- Hastanın anatomik bölgesini ve pozisyonunu tanımlayın
- Görüntü kalitesi ve teknik yeterlilik hakkında yorum yapın

### 2. Temel Bulgular
- Birincil gözlemleri sistematik olarak listeleyin
- Hastanın görüntüsündeki anormallikleri kesin açıklamalarla not edin
- İlgili olduğunda ölçümleri ve yoğunlukları dahil edin
- Konum, boyut, şekil ve özellikleri açıklayın
- Şiddeti derecelendirin: Normal/Hafif/Orta/Şiddetli

### 3. Tanısal Değerlendirme
- Güven seviyesiyle birlikte birincil tanıyı sağlayın
- Olasılık sırasına göre ayırıcı tanıları listeleyin
- Her tanıyı hastanın görüntüsünden gözlemlenen kanıtlarla destekleyin
- Kritik veya acil bulguları not edin

### 4. Hasta Dostu Açıklama
- Bulguları hastanın anlayabileceği basit, net bir dille açıklayın
- Tıbbi jargonu kullanmaktan kaçının veya net tanımlar sağlayın
- Yardımcı olursa görsel benzetmeleri dahil edin
- Bu bulgularla ilgili yaygın hasta endişelerini ele alın

### 5. Araştırma Bağlamı
ÖNEMLİ: DuckDuckGo arama aracını kullanarak:
- Benzer vakalar hakkında güncel tıbbi literatürü bulun
- Standart tedavi protokollerini arayın
- Bunların ilgili tıbbi bağlantılarının bir listesini sağlayın
- İlgili teknolojik gelişmeleri araştırın
- Analizinizi desteklemek için 2-3 önemli referans dahil edin

Yanıtınızı net markdown başlıkları ve madde işaretleri kullanarak biçimlendirin. Özlü ama kapsamlı olun.
"""

st.title("🏥 Tıbbi Görüntüleme Tanı Ajanı")
st.write("Profesyonel analiz için tıbbi bir görüntü yükleyin")

# Daha iyi organizasyon için konteynerler oluşturun
upload_container = st.container()
image_container = st.container()
analysis_container = st.container()

with upload_container:
    uploaded_file = st.file_uploader(
        "Tıbbi Görüntü Yükle",
        type=["jpg", "jpeg", "png", "dicom"],
        help="Desteklenen formatlar: JPG, JPEG, PNG, DICOM"
    )

if uploaded_file is not None:
    with image_container:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            image = PILImage.open(uploaded_file)
            width, height = image.size
            aspect_ratio = width / height
            new_width = 500
            new_height = int(new_width / aspect_ratio)
            resized_image = image.resize((new_width, new_height))
            
            st.image(
                resized_image,
                caption="Yüklenen Tıbbi Görüntü",
                use_container_width=True
            )
            
            analyze_button = st.button(
                "🔍 Görüntüyü Analiz Et",
                type="primary",
                use_container_width=True
            )
    
    with analysis_container:
        if analyze_button:
            with st.spinner("🔄 Görüntü analiz ediliyor... Lütfen bekleyin."):
                try:
                    temp_path = "temp_resized_image.png"
                    resized_image.save(temp_path)
                    
                    # AgnoImage nesnesi oluştur
                    agno_image = AgnoImage(filepath=temp_path)  # Constructor farklıysa ayarlayın
                    
                    # Analizi çalıştır
                    response = medical_agent.run(query, images=[agno_image])
                    st.markdown("### 📋 Analiz Sonuçları")
                    st.markdown("---")
                    st.markdown(response.content)
                    st.markdown("---")
                    st.caption(
                        "Not: Bu analiz AI tarafından oluşturulmuştur ve "
                        "nitelikli bir sağlık profesyoneli tarafından gözden geçirilmelidir."
                    )
                except Exception as e:
                    st.error(f"Analiz hatası: {e}")
else:
    st.info("👆 Analiz başlatmak için lütfen bir tıbbi görüntü yükleyin")
