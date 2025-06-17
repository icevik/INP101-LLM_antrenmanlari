# Gerekli kütüphaneleri içe aktar
import streamlit as st
from scrapegraphai.graphs import SmartScraperGraph

# Streamlit uygulamasını ayarla
st.title("Web Kazıma AI Ajanı 🕵️‍♂️")
st.caption("Bu uygulama Llama 3.2 kullanarak bir web sitesini kazımanıza olanak tanır")

# SmartScraperGraph için yapılandırmayı ayarla
graph_config = {
    "llm": {
        "model": "ollama/llama3.2",
        "temperature": 0,
        "format": "json",  # Ollama formatın açıkça belirtilmesini gerektirir
        "base_url": "http://localhost:11434",  # Ollama URL'sini ayarla
    },
    "embeddings": {
        "model": "ollama/nomic-embed-text",
        "base_url": "http://localhost:11434",  # Ollama URL'sini ayarla
    },
    "verbose": True,
}
# Kazınacak web sitesinin URL'sini al
url = st.text_input("Kazımak istediğiniz web sitesinin URL'sini girin")
# Kullanıcı istemini al
user_prompt = st.text_input("AI ajanının web sitesinden ne kazımasını istiyorsunuz?")

# SmartScraperGraph nesnesini oluştur
smart_scraper_graph = SmartScraperGraph(
    prompt=user_prompt,
    source=url,
    config=graph_config
)
# Web sitesini kazı
if st.button("Kazı"):
    result = smart_scraper_graph.run()
    st.write(result)
