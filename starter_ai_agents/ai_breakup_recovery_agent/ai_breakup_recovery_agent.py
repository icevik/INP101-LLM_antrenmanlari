from agno.agent import Agent
from agno.models.google import Gemini
from agno.media import Image as AgnoImage
from agno.tools.duckduckgo import DuckDuckGoTools
import streamlit as st
from typing import List, Optional
import logging
from pathlib import Path
import tempfile
import os

# Sadece hatalar için loglama yapılandırması
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

def initialize_agents(api_key: str) -> tuple[Agent, Agent, Agent, Agent]:
    try:
        model = Gemini(id="gemini-2.0-flash-exp", api_key=api_key)
        
        therapist_agent = Agent(
            model=model,
            name="Terapist Ajanı",
            instructions=[
                "Sen empatik bir terapistsin:",
                "1. Duyguları empatiyle dinler ve doğrular",
                "2. Ruh halini hafifletmek için nazik mizah kullanır",
                "3. İlgili ayrılık deneyimlerini paylaşır",
                "4. Teselli edici sözler ve cesaret verir",
                "5. Duygusal bağlam için hem metin hem de görsel girdileri analiz eder",
                "Yanıtlarında destekleyici ve anlayışlı ol"
            ],
            markdown=True
        )

        closure_agent = Agent(
            model=model,
            name="Kapanış Uzmanı",
            instructions=[
                "Sen bir kapanış uzmanısın:",
                "1. Gönderilmemiş duygular için duygusal mesajlar oluşturur",
                "2. Ham, dürüst duyguları ifade etmeye yardımcı olur",
                "3. Mesajları başlıklarla net bir şekilde biçimlendirir",
                "4. Tonun içten ve samimi olmasını sağlar",
                "Duygusal boşalma ve kapanışa odaklan"
            ],
            markdown=True
        )

        routine_planner_agent = Agent(
            model=model,
            name="Rutin Planlayıcı",
            instructions=[
                "Sen bir iyileşme rutini planlayıcısısın:",
                "1. 7 günlük iyileşme görevleri tasarlar",
                "2. Eğlenceli aktiviteler ve öz bakım görevleri içerir",
                "3. Sosyal medya detoks stratejileri önerir",
                "4. Güçlendirici çalma listeleri oluşturur",
                "Pratik iyileşme adımlarına odaklan"
            ],
            markdown=True
        )

        brutal_honesty_agent = Agent(
            model=model,
            name="Acımasız Dürüstlük Uzmanı",
            tools=[DuckDuckGoTools()],
            instructions=[
                "Sen doğrudan geri bildirim uzmanısın:",
                "1. Ayrılıklar hakkında ham, nesnel geri bildirim verir",
                "2. İlişki başarısızlıklarını net bir şekilde açıklar",
                "3. Sert, gerçekçi dil kullanır",
                "4. İleriye dönük nedenler sunar",
                "Şekerleme yapmadan dürüst içgörülere odaklan"
            ],
            markdown=True
        )
        
        return therapist_agent, closure_agent, routine_planner_agent, brutal_honesty_agent
    except Exception as e:
        st.error(f"Ajanlar başlatılırken hata oluştu: {str(e)}")
        return None, None, None, None

# Sayfa yapılandırması ve UI öğeleri
st.set_page_config(
    page_title="💔 Ayrılık İyileşme Ekibi",
    page_icon="💔",
    layout="wide"
)

# API anahtarı girişi için kenar çubuğu
with st.sidebar:
    st.header("🔑 API Yapılandırması")

    if "api_key_input" not in st.session_state:
        st.session_state.api_key_input = ""
        
    api_key = st.text_input(
        "Gemini API Anahtarınızı Girin",
        value=st.session_state.api_key_input,
        type="password",
        help="API anahtarınızı Google AI Studio'dan alın",
        key="api_key_widget"  
    )

    if api_key != st.session_state.api_key_input:
        st.session_state.api_key_input = api_key
    
    if api_key:
        st.success("API Anahtarı sağlandı! ✅")
    else:
        st.warning("Devam etmek için lütfen API anahtarınızı girin")
        st.markdown("""
        API anahtarınızı almak için:
        1. [Google AI Studio](https://makersuite.google.com/app/apikey)'ya gidin
        2. [Google Cloud Console](https://console.developers.google.com/apis/api/generativelanguage.googleapis.com)'da Generative Language API'yi etkinleştirin
        """)

# Ana içerik
st.title("💔 Ayrılık İyileşme Ekibi")
st.markdown("""
    ### AI destekli ayrılık iyileşme ekibiniz size yardımcı olmak için burada!
    Duygularınızı ve sohbet ekran görüntülerinizi paylaşın, bu zor zamanı birlikte atlatmanıza yardımcı olalım.
""")

# Giriş bölümü
col1, col2 = st.columns(2)

with col1:
    st.subheader("Duygularınızı Paylaşın")
    user_input = st.text_area(
        "Nasıl hissediyorsunuz? Ne oldu?",
        height=150,
        placeholder="Hikayenizi anlatın..."
    )
    
with col2:
    st.subheader("Sohbet Ekran Görüntülerini Yükleyin")
    uploaded_files = st.file_uploader(
        "Sohbet ekran görüntülerinizi yükleyin (isteğe bağlı)",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        key="screenshots"
    )
    
    if uploaded_files:
        for file in uploaded_files:
            st.image(file, caption=file.name, use_container_width=True)

# İşlem düğmesi ve API anahtarı kontrolü
if st.button("İyileşme Planını Al 💝", type="primary"):
    if not st.session_state.api_key_input:
        st.warning("Lütfen önce kenar çubuğundan API anahtarınızı girin!")
    else:
        therapist_agent, closure_agent, routine_planner_agent, brutal_honesty_agent = initialize_agents(st.session_state.api_key_input)
        
        if all([therapist_agent, closure_agent, routine_planner_agent, brutal_honesty_agent]):
            if user_input or uploaded_files:
                try:
                    st.header("Kişiselleştirilmiş İyileşme Planınız")
                    
                    def process_images(files):
                        processed_images = []
                        for file in files:
                            try:
                                temp_dir = tempfile.gettempdir()
                                temp_path = os.path.join(temp_dir, f"temp_{file.name}")
                                
                                with open(temp_path, "wb") as f:
                                    f.write(file.getvalue())
                                
                                agno_image = AgnoImage(filepath=Path(temp_path))
                                processed_images.append(agno_image)
                                
                            except Exception as e:
                                logger.error(f"Görüntü işlenirken hata oluştu {file.name}: {str(e)}")
                                continue
                        return processed_images
                    
                    all_images = process_images(uploaded_files) if uploaded_files else []
                    
                    # Terapist Analizi
                    with st.spinner("🤗 Empatik destek alınıyor..."):
                        therapist_prompt = f"""
                        Duygusal durumu analiz et ve empatik destek sağla:
                        Kullanıcının mesajı: {user_input}
                        
                        Lütfen şunları içeren şefkatli bir yanıt ver:
                        1. Duyguların doğrulanması
                        2. Nazik teselli sözleri
                        3. İlgili deneyimler
                        4. Cesaret verici sözler
                        """
                        
                        response = therapist_agent.run(
                            message=therapist_prompt,
                            images=all_images
                        )
                        
                        st.subheader("🤗 Duygusal Destek")
                        st.markdown(response.content)
                    
                    # Kapanış Mesajları
                    with st.spinner("✍️ Kapanış mesajları hazırlanıyor..."):
                        closure_prompt = f"""
                        Şunlara dayanarak duygusal kapanış oluştur:
                        Kullanıcının duyguları: {user_input}
                        
                        Lütfen şunları sağla:
                        1. Gönderilmemiş mesajlar için şablon
                        2. Duygusal boşalma egzersizleri
                        3. Kapanış ritüelleri
                        4. İleriye dönük stratejiler
                        """
                        
                        response = closure_agent.run(
                            message=closure_prompt,
                            images=all_images
                        )
                        
                        st.subheader("✍️ Kapanış Bulma")
                        st.markdown(response.content)
                    
                    # İyileşme Planı
                    with st.spinner("📅 İyileşme planınız oluşturuluyor..."):
                        routine_prompt = f"""
                        Şunlara dayanarak 7 günlük iyileşme planı tasarla:
                        Mevcut durum: {user_input}
                        
                        Şunları içersin:
                        1. Günlük aktiviteler ve görevler
                        2. Öz bakım rutinleri
                        3. Sosyal medya yönergeleri
                        4. Ruh halini yükselten müzik önerileri
                        """
                        
                        response = routine_planner_agent.run(
                            message=routine_prompt,
                            images=all_images
                        )
                        
                        st.subheader("📅 İyileşme Planınız")
                        st.markdown(response.content)
                    
                    # Dürüst Geri Bildirim
                    with st.spinner("💪 Dürüst bakış açısı alınıyor..."):
                        honesty_prompt = f"""
                        Şunlar hakkında dürüst, yapıcı geri bildirim ver:
                        Durum: {user_input}
                        
                        Şunları içersin:
                        1. Nesnel analiz
                        2. Büyüme fırsatları
                        3. Gelecek görünümü
                        4. Uygulanabilir adımlar
                        """
                        
                        response = brutal_honesty_agent.run(
                            message=honesty_prompt,
                            images=all_images
                        )
                        
                        st.subheader("💪 Dürüst Bakış Açısı")
                        st.markdown(response.content)
                            
                except Exception as e:
                    logger.error(f"Analiz sırasında hata oluştu: {str(e)}")
                    st.error("Analiz sırasında bir hata oluştu. Lütfen ayrıntılar için günlükleri kontrol edin.")
            else:
                st.warning("Yardım almak için lütfen duygularınızı paylaşın veya ekran görüntüleri yükleyin.")
        else:
            st.error("Ajanlar başlatılamadı. Lütfen API anahtarınızı kontrol edin.")

# Alt bilgi
st.markdown("---")
st.markdown("""
    <div style='text-align: center'>
        <p>Ayrılık İyileşme Ekibi tarafından ❤️ ile yapıldı</p>
        <p>İyileşme yolculuğunuzu #AyrılıkİyileşmeEkibi ile paylaşın</p>
    </div>
""", unsafe_allow_html=True)