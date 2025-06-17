import streamlit as st
import asyncio
from manager import TourManager
from agents import set_default_openai_key
import json

def tts(text):
    from pathlib import Path
    from openai import OpenAI

    client = OpenAI()
    speech_file_path = Path(__file__).parent / f"speech_tour.mp3"
        
    response = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="nova",
        input=text,
        instructions="""Sen samimi ve ilgi çekici bir tur rehberisin. Sanki ziyaretçiyle birlikte yürüyormuş gibi doğal ve sohbet eder gibi konuş. 
        Sıcak, davetkar bir ton kullan. Robotik veya resmi dilden kaçın. Turu, bilgili bir arkadaşla rahat bir sohbet gibi hissettir.
        Konular arasında doğal geçişler yap ve coşkulu ama rahat bir tempo sürdür."""
        )
    response.stream_to_file(speech_file_path)
    return speech_file_path

def run_async(func, *args, **kwargs):
    try:
        return asyncio.run(func(*args, **kwargs))
    except RuntimeError:
        loop = asyncio.get_event_loop()
        return loop.run_until_complete(func(*args, **kwargs))

# Daha iyi bir UI için sayfa yapılandırması
st.set_page_config(
    page_title="AI Sesli Tur Rehberi",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# API anahtarı için kenar çubuğu
with st.sidebar:
    st.title("🔑 Ayarlar")
    api_key = st.text_input("OpenAI API Anahtarı:", type="password")
    if api_key:
        st.session_state["OPENAI_API_KEY"] = api_key
        st.success("API anahtarı kaydedildi!")

set_default_openai_key(api_key)

# Ana içerik
st.title("🎧 AI Sesli Tur Rehberi")
st.markdown("""
    <div class='welcome-card'>
        <h3>Kişiselleştirilmiş sesli tur rehberinize hoş geldiniz!</h3>
        <p>İlgi alanlarınıza göre özelleştirilmiş, doğal sesli, ilgi çekici bir turla herhangi bir yeri keşfetmenize yardımcı olacağım.</p>
    </div>
""", unsafe_allow_html=True)

# Kartlarla temiz bir düzen oluştur
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📍 Nereyi keşfetmek istersiniz?")
    location = st.text_input("", placeholder="Bir şehir, anıt veya konum girin...")
    
    st.markdown("### 🎯 Neler ilginizi çekiyor?")
    interests = st.multiselect(
        "",
        options=["Tarih", "Mimari", "Mutfak", "Kültür"],
        default=["Tarih", "Mimari"],
        help="Öğrenmek istediğiniz konuları seçin"
    )

with col2:
    st.markdown("### ⏱️ Tur Ayarları")
    duration = st.slider(
        "Tur Süresi (dakika)",
        min_value=5,
        max_value=60,
        value=10,
        step=5,
        help="Turunuzun ne kadar sürmesini istediğinizi seçin"
    )
    
    st.markdown("### 🎙️ Ses Ayarları")
    voice_style = st.selectbox(
        "Rehberin Ses Tarzı",
        options=["Samimi & Rahat", "Profesyonel & Detaylı", "Coşkulu & Enerjik"],
        help="Tur rehberinizin kişiliğini seçin"
    )

# Tur Oluştur Butonu
if st.button("🎧 Tur Oluştur", type="primary"):
    if "OPENAI_API_KEY" not in st.session_state:
        st.error("Lütfen kenar çubuğuna OpenAI API anahtarınızı girin.")
    elif not location:
        st.error("Lütfen bir konum girin.")
    elif not interests:
        st.error("Lütfen en az bir ilgi alanı seçin.")
    else:
        with st.spinner(f"{location} için kişiselleştirilmiş turunuz oluşturuluyor..."):
            mgr = TourManager()
            final_tour = run_async(
                mgr.run, location, interests, duration
            )

            # Tur içeriğini genişletilebilir bir bölümde göster
            with st.expander("📝 Tur İçeriği", expanded=True):
                st.markdown(final_tour)
            
            # Ses oluşturma için ilerleme çubuğu ekle
            with st.spinner("🎙️ Sesli tur oluşturuluyor..."):
                progress_bar = st.progress(0)
                tour_audio = tts(final_tour)
                progress_bar.progress(100)
            
            # Özel stil ile ses oynatıcıyı göster
            st.markdown("### 🎧 Turunuzu Dinleyin")
            st.audio(tour_audio, format="audio/mp3")
            
            # Ses için indirme butonu ekle
            with open(tour_audio, "rb") as file:
                st.download_button(
                    label="📥 Sesli Turu İndir",
                    data=file,
                    file_name=f"{location.lower().replace(' ', '_')}_tur.mp3",
                    mime="audio/mp3"
                )