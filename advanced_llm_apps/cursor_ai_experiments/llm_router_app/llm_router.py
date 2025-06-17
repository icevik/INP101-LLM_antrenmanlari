import os

os.environ["OPENAI_API_KEY"] = "your_openai_api_key"
os.environ['TOGETHERAI_API_KEY'] = "your_togetherai_api_key"

import streamlit as st
from routellm.controller import Controller

# RouteLLM istemcisini başlat
client = Controller(
    routers=["mf"],
    strong_model="gpt-4o-mini",
    weak_model="together_ai/meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
)

# Streamlit uygulamasını ayarla
st.title("RouteLLM Sohbet Uygulaması")

# Sohbet geçmişini başlat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sohbet mesajlarını göster
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "model" in message:
            st.caption(f"Kullanılan model: {message['model']}")

# Sohbet girişi
if prompt := st.chat_input("Mesajınız nedir?"):
    # Kullanıcı mesajını sohbet geçmişine ekle
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # RouteLLM yanıtını al
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        response = client.chat.completions.create(
            model="router-mf-0.11593",
            messages=[{"role": "user", "content": prompt}]
        )
        message_content = response['choices'][0]['message']['content']
        model_name = response['model']
        
        # Asistanın yanıtını göster
        message_placeholder.markdown(message_content)
        st.caption(f"Kullanılan model: {model_name}")
    
    # Asistanın yanıtını sohbet geçmişine ekle
    st.session_state.messages.append({"role": "assistant", "content": message_content, "model": model_name})