# Gerekli kütüphaneleri içe aktar
import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.arxiv import ArxivTools

# Streamlit uygulamasını ayarla
st.title("Araştırma Makaleleriyle Sohbet 🔎🤖")
st.caption("Bu uygulama, OpenAI GPT-4o modelini kullanarak arXiv araştırma makaleleriyle sohbet etmenizi sağlar.")

# Kullanıcıdan OpenAI API anahtarını al
openai_access_token = st.text_input("OpenAI API Anahtarı", type="password")

# OpenAI API anahtarı sağlandıysa, Asistan örneği oluştur
if openai_access_token:
    # Asistan örneği oluştur
    assistant = Agent(
    model=OpenAIChat(
        id="gpt-4o",
        max_tokens=1024,
        temperature=0.9,
        api_key=openai_access_token) , tools=[ArxivTools()]
    )

    # Kullanıcıdan arama sorgusunu al
    query= st.text_input("Arama Sorgusunu Girin", type="default")
    
    if query:
        # AI Asistanı kullanarak web'de ara
        response = assistant.run(query, stream=False)
        st.write(response.content)