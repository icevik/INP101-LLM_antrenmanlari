import streamlit as st
from openai import OpenAI

# Streamlit Uygulamasını Ayarla
st.title("Yerel ChatGPT Bellekli 🦙")
st.caption("LM Studio kullanarak yerel olarak barındırılan bellekli Llama-3 ile sohbet edin 💯")

# LM Studio kullanarak yerel sunucu kurulumuna işaret et
client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

# Sohbet geçmişini başlat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sohbet geçmişini göster
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Kullanıcı girişini kabul et
if prompt := st.chat_input("Nasılsın?"):
    st.session_state.messages.append({"role": "system", "content": "Giriş /add ile başlıyorsa, bir istemle devam etme."})
    # Kullanıcı mesajını sohbet geçmişine ekle
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Kullanıcı mesajını sohbet mesajı konteynerinde göster
    with st.chat_message("user"):
        st.markdown(prompt)
    # Yanıt oluştur
    response = client.chat.completions.create(
        model="lmstudio-community/Meta-Llama-3-8B-Instruct-GGUF",
        messages=st.session_state.messages, temperature=0.7
    )
    # Asistan yanıtını sohbet geçmişine ekle
    st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})
    # Asistan yanıtını sohbet mesajı konteynerinde göster
    with st.chat_message("assistant"):
        st.markdown(response.choices[0].message.content)
