# Gerekli kütüphaneleri içe aktar
import tempfile
from embedchain import App
from embedchain.loaders.github import GithubLoader
import streamlit as st
import os

GITHUB_TOKEN = os.getenv("GitHub Token'ınız")

def get_loader():
    loader = GithubLoader(
        config={
            "token": GITHUB_TOKEN
        }
    )
    return loader

if "loader" not in st.session_state:
    st.session_state['loader'] = get_loader()

loader = st.session_state.loader

# embedchain_bot fonksiyonunu tanımla
def embedchain_bot(db_path):
    return App.from_config(
        config={
            "llm": {"provider": "ollama", "config": {"model": "llama3:instruct", "max_tokens": 250, "temperature": 0.5, "stream": True, "base_url": 'http://localhost:11434'}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "ollama", "config": {"model": "llama3:instruct", "base_url": 'http://localhost:11434'}},
        }
    )

def load_repo(git_repo):
    global app
    # Repoyu bilgi tabanına ekle
    print(f"{git_repo} bilgi tabanına ekleniyor!")
    app.add("repo:" + git_repo + " " + "type:repo", data_type="github", loader=loader)
    st.success(f"{git_repo} bilgi tabanına eklendi!")


def make_db_path():
    ret = tempfile.mkdtemp(suffix="chroma")
    print(f"Chroma DB {ret} konumunda oluşturuldu")    
    return ret

# Streamlit uygulamasını oluştur
st.title("GitHub Deposu ile Sohbet 💬")
st.caption("Bu uygulama, Ollama ile çalışan Llama-3 kullanarak bir GitHub Deposu ile sohbet etmenizi sağlar")

# Embedchain Uygulamasını başlat
if "app" not in st.session_state:
    st.session_state['app'] = embedchain_bot(make_db_path())

app = st.session_state.app

# Kullanıcıdan GitHub deposunu al
git_repo = st.text_input("GitHub Deposunu Girin", type="default")

if git_repo and ("repos" not in st.session_state or git_repo not in st.session_state.repos):
    if "repos" not in st.session_state:
        st.session_state["repos"] = [git_repo]
    else:
        st.session_state.repos.append(git_repo)
    load_repo(git_repo)


# GitHub Deposu hakkında bir soru sor
prompt = st.text_input("GitHub Deposu hakkında herhangi bir soru sorun")
# GitHub Deposu ile sohbet et
if prompt:
    answer = st.session_state.app.chat(prompt)
    st.write(answer)