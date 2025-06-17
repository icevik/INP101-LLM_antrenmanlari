# Gerekli kütüphaneleri içe aktar
from embedchain.pipeline import Pipeline as App
from embedchain.loaders.github import GithubLoader
import streamlit as st
import os

loader = GithubLoader(
    config={
        "token":"GitHub Token'ınız",
        }
    )

# Streamlit uygulamasını oluştur
st.title("GitHub Deposu ile Sohbet 💬")
st.caption("Bu uygulama, OpenAI API kullanarak bir GitHub Deposu ile sohbet etmenizi sağlar")

# Kullanıcıdan OpenAI API anahtarını al
openai_access_token = st.text_input("OpenAI API Anahtarı", type="password")

# OpenAI API anahtarı sağlanırsa, App örneğini oluştur
if openai_access_token:
    os.environ["OPENAI_API_KEY"] = openai_access_token
    # Embedchain App örneğini oluştur
    app = App()
    # Kullanıcıdan GitHub deposunu al
    git_repo = st.text_input("GitHub Deposunu Girin", type="default")
    if git_repo:
        # Depoyu bilgi tabanına ekle
        app.add("repo:" + git_repo + " " + "type:repo", data_type="github", loader=loader)
        st.success(f"{git_repo} bilgi tabanına eklendi!")
        # GitHub Deposu hakkında bir soru sor
        prompt = st.text_input("GitHub Deposu hakkında herhangi bir soru sorun")
        # GitHub Deposu ile sohbet et
        if prompt:
            answer = app.chat(prompt)
            st.write(answer)