import streamlit as st
from ollama import Client

# Ollama istemcisini başlat
client = Client()

# Streamlit sayfasını ayarla
st.set_page_config(page_title="Yerel ChatGPT Klonu", page_icon="🤖", layout="wide")
st.title("🤖 Yerel ChatGPT Klonu")

# Sohbet geçmişini başlat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sohbet mesajlarını göster
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Kullanıcı girişi
if prompt := st.chat_input("Ne düşünüyorsun?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI yanıtı oluştur
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        for response in client.chat(model="llama3.1:latest", messages=st.session_state.messages, stream=True):
            full_response += response['message']['content']
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    st.session_state.messages.append({"role": "assistant", "content": full_response})

# Bilgi ile yan panel ekle
st.sidebar.title("Hakkında")
st.sidebar.info("Bu, Ollama'nın llama3.1:latest modeli ve Streamlit kullanılarak oluşturulmuş yerel bir ChatGPT klonudur.")
st.sidebar.markdown("---")
st.sidebar.markdown("❤️ ile [Adınız] tarafından yapıldı")