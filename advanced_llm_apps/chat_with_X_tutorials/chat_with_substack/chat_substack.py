import streamlit as st
from embedchain import App
import tempfile

# embedchain_bot fonksiyonunu tanımla
def embedchain_bot(db_path, api_key):
    return App.from_config(
        config={
            "llm": {"provider": "openai", "config": {"model": "gpt-4-turbo", "temperature": 0.5, "api_key": api_key}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "openai", "config": {"api_key": api_key}},
        }
    )

st.title("Substack Bülteni ile Sohbet 📝")
st.caption("Bu uygulama, OpenAI API kullanarak Substack bülteni ile sohbet etmenizi sağlar")

# Kullanıcıdan OpenAI API anahtarını al
openai_access_token = st.text_input("OpenAI API Anahtarı", type="password")

if openai_access_token:
    # Veritabanını saklamak için geçici bir dizin oluştur
    db_path = tempfile.mkdtemp()
    # Embedchain App örneği oluştur
    app = embedchain_bot(db_path, openai_access_token)

    # Kullanıcıdan Substack blog URL'sini al
    substack_url = st.text_input("Substack Bülten URL'sini Girin", type="default")

    if substack_url:
        # Substack blogunu bilgi tabanına ekle
        app.add(substack_url, data_type='substack')
        st.success(f"{substack_url} bilgi tabanına eklendi!")

        # Substack blogu hakkında bir soru sor
        query = st.text_input("Substack bülteni hakkında herhangi bir soru sorun!")

        # Substack blogunu sorgula
        if query:
            result = app.query(query)
            st.write(result)
