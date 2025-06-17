# Gerekli kütüphaneleri içe aktar
import streamlit as st
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.arxiv import ArxivTools

# Streamlit uygulamasını ayarla
st.title("Araştırma Makaleleriyle Sohbet 🔎🤖")
st.caption("Bu uygulama, yerel olarak çalışan Llama-3 kullanarak arXiv araştırma makaleleriyle sohbet etmenizi sağlar.")

# Asistan örneğini oluştur
assistant = Agent(
model=Ollama(
    id="llama3.1:8b") , tools=[ArxivTools()], show_tool_calls=True
)

# Kullanıcıdan arama sorgusunu al
query= st.text_input("Arama Sorgusunu Girin", type="default")

if query:
    # AI Asistanı kullanarak web'de ara
    response = assistant.run(query, stream=False)
    st.write(response.content)