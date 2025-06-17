import streamlit as st
from agno.agent import Agent
from agno.models.google import Gemini
from agno.media import Video
import time
from pathlib import Path
import tempfile

st.set_page_config(
    page_title="Çok Modlu Yapay Zeka Ajanı",
    page_icon="🧬",
    layout="wide"
)

st.title("Çok Modlu Yapay Zeka Ajanı 🧬")

# Kullanıcıdan Gemini API anahtarını al
gemini_api_key = st.text_input("Gemini API Anahtarınızı Girin", type="password")

# Her iki yeteneğe sahip tek ajanı başlat
@st.cache_resource
def initialize_agent(api_key):
    return Agent(
        name="Çok Modlu Analist",
        model=Gemini(id="gemini-2.0-flash", api_key=api_key),
        markdown=True,
    )

if gemini_api_key:
    agent = initialize_agent(gemini_api_key)

    # Dosya yükleyici
    uploaded_file = st.file_uploader("Video dosyası yükleyin", type=['mp4', 'mov', 'avi'])

    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
            tmp_file.write(uploaded_file.read())
            video_path = tmp_file.name
        
        st.video(video_path)
        
        user_prompt = st.text_area(
            "Ne öğrenmek istersiniz?",
            placeholder="Video ile ilgili herhangi bir soru sorun - Yapay Zeka Ajanı analiz edecek ve gerekirse web'de arama yapacak",
            help="Video içeriği hakkında sorular sorabilir ve web'den ilgili bilgileri alabilirsiniz"
        )
        
        if st.button("Analiz Et & Araştır"):
            if not user_prompt:
                st.warning("Lütfen sorunuzu girin.")
            else:
                try:
                    with st.spinner("Video işleniyor ve araştırılıyor..."):
                        video = Video(filepath=video_path)
                        
                        prompt = f"""
                        Önce bu videoyu analiz edin ve ardından aşağıdaki soruyu hem video analizi hem de web araştırması kullanarak yanıtlayın: {user_prompt}
                        
                        Pratik, uygulanabilir bilgilere odaklanan kapsamlı bir yanıt sağlayın.
                        """
                        
                        result = agent.run(prompt, videos=[video])
                        
                    st.subheader("Sonuç")
                    st.markdown(result.content)

                except Exception as e:
                    st.error(f"Bir hata oluştu: {str(e)}")
                finally:
                    Path(video_path).unlink(missing_ok=True)
    else:
        st.info("Lütfen analiz için bir video yükleyin.")
else:
    st.warning("Devam etmek için lütfen Gemini API anahtarınızı girin.")

st.markdown("""
    <style>
    .stTextArea textarea {
        height: 100px;
    }
    </style>
    """, unsafe_allow_html=True)