# Gerekli kütüphaneleri içe aktar
import streamlit as st
from agno.agent import Agent
from agno.tools.hackernews import HackerNews
from agno.models.ollama import Ollama

# Streamlit uygulamasını ayarla
st.title("Llama-3 Kullanan Çoklu-Ajan AI Araştırmacı 🔍🤖")
st.caption("Bu uygulama, HackerNews'deki en iyi hikayeleri ve kullanıcıları araştırmanıza ve blog yazıları, raporlar ve sosyal medya gönderileri oluşturmanıza olanak tanır.")

# Asistan örneklerini oluştur
story_researcher = Agent(
    name="HackerNews Hikaye Araştırmacısı",
    role="Hackernews hikayelerini ve kullanıcılarını araştırır.",
    tools=[HackerNews()],
    model=Ollama(id="llama3.2", max_tokens=1024)
)

user_researcher = Agent(
    name="HackerNews Kullanıcı Araştırmacısı",
    role="URL'lerden makaleleri okur.",
    tools=[HackerNews()],
    model=Ollama(id="llama3.2", max_tokens=1024)
)

hn_assistant = Agent(
    name="Hackernews Ekibi",
    team=[story_researcher, user_researcher],
    model=Ollama(id="llama3.2", max_tokens=1024)
)

# Rapor sorgusu için giriş alanı
query = st.text_input("Rapor sorgunuzu girin")

if query:
    # Asistanın yanıtını al
    response = hn_assistant.run(query, stream=False)
    st.write(response.content)