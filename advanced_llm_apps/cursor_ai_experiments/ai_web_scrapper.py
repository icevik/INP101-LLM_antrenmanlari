import streamlit as st
from scrapegraphai.graphs import SmartScraperGraph

# Streamlit uygulama başlığı
st.title("AI Web Kazıyıcı")

# Kullanıcı istemi ve kaynak URL için giriş alanları
prompt = st.text_input("Çıkarmak istediğiniz bilgiyi girin:")
source_url = st.text_input("Kaynak URL'yi girin:")

# OpenAI API anahtarı için giriş alanı
api_key = st.text_input("OpenAI API anahtarınızı girin:", type="password")

# Kazıma işlemi için yapılandırma
graph_config = {
    "llm": {
        "api_key": api_key,
        "model": "openai/gpt-4o-mini",
    },
    "verbose": True,
    "headless": False,
}

# Kazıma işlemini başlatmak için düğme
if st.button("Kazı"):
    if prompt and source_url and api_key:
        # SmartScraperGraph örneğini oluştur
        smart_scraper_graph = SmartScraperGraph(
            prompt=prompt,
            source=source_url,
            config=graph_config
        )

        # İşlemi çalıştır
        result = smart_scraper_graph.run()

        # Sonucu göster
        st.write(result)
    else:
        st.error("Lütfen tüm gerekli girişleri sağlayın.")

# Kullanıcı için talimatlar
st.markdown("""
### Talimatlar
1. İlk giriş kutusuna çıkarmak istediğiniz bilgiyi girin.
2. Bilgiyi çıkarmak istediğiniz kaynak URL'yi girin.
3. OpenAI API anahtarınızı girin.
4. Kazıma işlemini başlatmak için "Kazı" düğmesine tıklayın.
""")