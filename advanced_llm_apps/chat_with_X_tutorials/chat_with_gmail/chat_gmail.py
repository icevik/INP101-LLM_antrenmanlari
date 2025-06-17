import tempfile
import streamlit as st
from embedchain import App

# embedchain_bot fonksiyonunu tanımla
def embedchain_bot(db_path, api_key):
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4-turbo", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

# Streamlit uygulamasını oluştur
st.title("Gmail Gelen Kutunuzla Sohbet Edin 📧")
st.caption("Bu uygulama, OpenAI API kullanarak Gmail gelen kutunuzla sohbet etmenizi sağlar")

# Kullanıcıdan OpenAI API anahtarını al
openai_access_token = st.text_input("OpenAI API Anahtarınızı Girin", type="password")

# Gmail filtresini statik olarak ayarla
gmail_filter = "to: me label:inbox"

# OpenAI API anahtarı sağlanmışsa Gmail verilerini bilgi tabanına ekle
if openai_access_token:
    # Veritabanını saklamak için geçici bir dizin oluştur
    db_path = tempfile.mkdtemp()
    # Embedchain App örneği oluştur
    app = embedchain_bot(db_path, openai_access_token)
    app.add(gmail_filter, data_type="gmail")
    st.success(f"Gelen Kutusundan e-postalar bilgi tabanına eklendi!")

    # E-postalar hakkında bir soru sor
    prompt = st.text_input("E-postalarınız hakkında herhangi bir soru sorun")

    # E-postalarla sohbet et
    if prompt:
        answer = app.query(prompt)
        st.write(answer)