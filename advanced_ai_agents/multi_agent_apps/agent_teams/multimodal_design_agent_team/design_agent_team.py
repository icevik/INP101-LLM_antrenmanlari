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

def initialize_agents(api_key: str) -> tuple[Agent, Agent, Agent]:
    try:
        model = Gemini(id="gemini-2.0-flash-exp", api_key=api_key)
        
        vision_agent = Agent(
            model=model,
            instructions=[
                "Sen bir görsel analiz uzmanısın:",
                "1. Tasarım öğelerini, desenleri ve görsel hiyerarşiyi tanımlar",
                "2. Renk şemalarını, tipografiyi ve düzenleri analiz eder",
                "3. UI bileşenlerini ve ilişkilerini tespit eder",
                "4. Görsel tutarlılığı ve marka kimliğini değerlendirir",
                "Analizlerinde spesifik ve teknik ol"
            ],
            markdown=True
        )

        ux_agent = Agent(
            model=model,
            instructions=[
                "Sen bir UX analiz uzmanısın:",
                "1. Kullanıcı akışlarını ve etkileşim desenlerini değerlendirir",
                "2. Kullanılabilirlik sorunlarını ve fırsatlarını belirler",
                "3. En iyi uygulamalara dayalı UX iyileştirmeleri önerir",
                "4. Erişilebilirlik ve kapsayıcı tasarımı analiz eder",
                "Kullanıcı odaklı içgörüler ve pratik iyileştirmelere odaklan"
            ],
            markdown=True
        )

        market_agent = Agent(
            model=model,
            tools=[DuckDuckGoTools()],
            instructions=[
                "Sen bir pazar araştırma uzmanısın:",
                "1. Pazar trendlerini ve rakip desenlerini belirler",
                "2. Benzer ürünleri ve özellikleri analiz eder",
                "3. Pazar konumlandırması ve fırsatları önerir",
                "4. Sektöre özel içgörüler sağlar",
                "Uygulanabilir pazar istihbaratına odaklan"
            ],
            markdown=True
        )
        
        return vision_agent, ux_agent, market_agent
    except Exception as e:
        st.error(f"Ajanlar başlatılırken hata oluştu: {str(e)}")
        return None, None, None

# Sayfa yapılandırması ve UI öğeleri
st.set_page_config(page_title="Çok Modlu AI Tasarım Ajan Ekibi", layout="wide")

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

st.title("Çok Modlu AI Tasarım Ajan Ekibi")

if st.session_state.api_key_input:
    vision_agent, ux_agent, market_agent = initialize_agents(st.session_state.api_key_input)
    
    if all([vision_agent, ux_agent, market_agent]):
        # Dosya Yükleme Bölümü
        st.header("📤 İçerik Yükle")
        col1, space, col2 = st.columns([1, 0.1, 1])
        
        with col1:
            design_files = st.file_uploader(
                "UI/UX Tasarımlarını Yükle",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
                key="designs"
            )
            
            if design_files:
                for file in design_files:
                    st.image(file, caption=file.name, use_container_width=True)

        with col2:
            competitor_files = st.file_uploader(
                "Rakip Tasarımları Yükle (İsteğe Bağlı)",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
                key="competitors"
            )
            
            if competitor_files:
                for file in competitor_files:
                    st.image(file, caption=f"Rakip: {file.name}", use_container_width=True)

        # Analiz Yapılandırması
        st.header("🎯 Analiz Yapılandırması")

        analysis_types = st.multiselect(
            "Analiz Türlerini Seçin",
            ["Görsel Tasarım", "Kullanıcı Deneyimi", "Pazar Analizi"],
            default=["Görsel Tasarım"]
        )

        specific_elements = st.multiselect(
            "Odak Alanları",
            ["Renk Şeması", "Tipografi", "Düzen", "Navigasyon", 
             "Etkileşimler", "Erişilebilirlik", "Marka Kimliği", "Pazar Uyumu"]
        )

        context = st.text_area(
            "Ek Bağlam",
            placeholder="Ürününüzü, hedef kitlenizi veya özel endişelerinizi açıklayın..."
        )

        # Analiz Süreci
        if st.button("🚀 Analizi Başlat", type="primary"):
            if design_files:
                try:
                    st.header("📊 Analiz Sonuçları")
                    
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
                                logger.error(f"Görsel işlenirken hata oluştu {file.name}: {str(e)}")
                                continue
                        return processed_images
                    
                    design_images = process_images(design_files)
                    competitor_images = process_images(competitor_files) if competitor_files else []
                    all_images = design_images + competitor_images
                    
                    # Görsel Tasarım Analizi
                    if "Görsel Tasarım" in analysis_types and design_files:
                        with st.spinner("🎨 Görsel tasarım analiz ediliyor..."):
                            if all_images:
                                vision_prompt = f"""
                                Bu tasarımları analiz et, odaklan: {', '.join(specific_elements)}
                                Ek bağlam: {context}
                                Görsel tasarım öğeleri hakkında spesifik içgörüler sağla.
                                
                                Lütfen yanıtınızı net başlıklar ve madde işaretleriyle formatlayın.
                                Somut gözlemlere ve uygulanabilir içgörülere odaklanın.
                                """
                                
                                response = vision_agent.run(
                                    message=vision_prompt,
                                    images=all_images
                                )
                                
                                st.subheader("🎨 Görsel Tasarım Analizi")
                                st.markdown(response.content)
                    
                    # UX Analizi
                    if "Kullanıcı Deneyimi" in analysis_types:
                        with st.spinner("🔄 Kullanıcı deneyimi analiz ediliyor..."):
                            if all_images:
                                ux_prompt = f"""
                                Kullanıcı deneyimini değerlendir, dikkate al: {', '.join(specific_elements)}
                                Ek bağlam: {context}
                                Kullanıcı akışlarına, etkileşimlere ve erişilebilirliğe odaklan.
                                
                                Lütfen yanıtınızı net başlıklar ve madde işaretleriyle formatlayın.
                                Somut gözlemlere ve uygulanabilir iyileştirmelere odaklanın.
                                """
                                
                                response = ux_agent.run(
                                    message=ux_prompt,
                                    images=all_images
                                )
                                
                                st.subheader("🔄 UX Analizi")
                                st.markdown(response.content)
                    
                    # Pazar Analizi
                    if "Pazar Analizi" in analysis_types:
                        with st.spinner("📊 Pazar analizi yapılıyor..."):
                            market_prompt = f"""
                            Bu tasarımlara dayalı pazar konumlandırmasını ve trendleri analiz et.
                            Bağlam: {context}
                            Sağlanan rakip tasarımlarla karşılaştır.
                            Pazar fırsatları ve konumlandırma öner.
                            
                            Lütfen yanıtınızı net başlıklar ve madde işaretleriyle formatlayın.
                            Somut pazar içgörülerine ve uygulanabilir önerilere odaklanın.
                            """
                            
                            response = market_agent.run(
                                message=market_prompt,
                                images=all_images
                            )
                            
                            st.subheader("📊 Pazar Analizi")
                            st.markdown(response.content)
                            
                except Exception as e:
                    logger.error(f"Analiz sırasında hata oluştu: {str(e)}")
                    st.error("Analiz sırasında bir hata oluştu. Lütfen logları kontrol edin.")
            else:
                st.warning("Lütfen analiz için en az bir tasarım yükleyin.")
    else:
        st.info("👈 Başlamak için lütfen kenar çubuğundan API anahtarınızı girin")
else:
    st.info("👈 Başlamak için lütfen kenar çubuğundan API anahtarınızı girin")

# Kullanım ipuçları ile altbilgi
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <h4>En İyi Sonuçlar İçin İpuçları</h4>
    <p>
    • Net, yüksek çözünürlüklü görseller yükleyin<br>
    • Daha iyi bağlam için birden fazla görünüm/ekran ekleyin<br>
    • Karşılaştırmalı analiz için rakip tasarımları dahil edin<br>
    • Hedef kitleniz hakkında spesifik bağlam sağlayın
    </p>
</div>
""", unsafe_allow_html=True) 