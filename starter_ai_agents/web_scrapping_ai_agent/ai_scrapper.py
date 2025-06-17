# Gerekli kütüphaneleri içe aktar
import streamlit as st
from scrapegraphai.graphs import SmartScraperGraph

# Streamlit uygulamasını ayarla
st.title("Web Kazıma AI Ajanı 🕵️‍♂️")
st.caption("Bu uygulama, OpenAI API kullanarak bir web sitesini kazımanıza olanak tanır")

# Kullanıcıdan OpenAI API anahtarını al
openai_access_token = st.text_input("OpenAI API Anahtarı", type="password")

if openai_access_token:
    model = st.radio(
        "Modeli seçin",
        ["gpt-3.5-turbo", "gpt-4"],
        index=0,
    )    
    graph_config = {
        "llm": {
            "api_key": openai_access_token,
            "model": model,
        },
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