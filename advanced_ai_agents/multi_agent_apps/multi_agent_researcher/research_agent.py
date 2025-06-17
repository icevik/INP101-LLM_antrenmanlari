# Gerekli kütüphaneleri içe aktar
import streamlit as st
from agno.agent import Agent
from agno.tools.hackernews import HackerNewsTools
from agno.models.openai import OpenAIChat

# Streamlit uygulamasını ayarla
st.title("Çoklu Ajan AI Araştırmacı 🔍🤖")
st.caption("Bu uygulama, HackerNews'daki en iyi hikayeleri ve kullanıcıları araştırmanıza ve bloglar, raporlar ve sosyal medya gönderileri yazmanıza olanak tanır.")

# Kullanıcıdan OpenAI API anahtarını al
openai_api_key = st.text_input("OpenAI API Anahtarı", type="password")

if openai_api_key:
    # Asistan örneklerini oluştur
    hikaye_arastirmacisi = Agent(
        name="HackerNews Hikaye Araştırmacısı",
        role="Hackernews hikayelerini ve kullanıcılarını araştırır.",
        tools=[HackerNewsTools()],
    )

    kullanici_arastirmacisi = Agent(
        name="HackerNews Kullanıcı Araştırmacısı",
        role="URL'lerden makaleleri okur.",
        tools=[HackerNewsTools()],
    )

    hn_asistani = Agent(
        name="Hackernews Ekibi",
        team=[hikaye_arastirmacisi, kullanici_arastirmacisi],
        model=OpenAIChat(
            id="gpt-4o",
            max_tokens=1024,
            temperature=0.5,
            api_key=openai_api_key
        )
    )

    # Rapor sorgusu için giriş alanı
    sorgu = st.text_input("Rapor sorgunuzu girin")

    if sorgu:
        # Asistanın yanıtını al
        yanit = hn_asistani.run(sorgu, stream=False)
        st.write(yanit.content)