# Gerekli kütüphaneleri içe aktar
import os
import tempfile
import streamlit as st
from embedchain import App
import base64
from streamlit_chat import message

# embedchain_bot fonksiyonunu tanımla
def embedchain_bot(db_path):
    return App.from_config(
        config={
            "llm": {"provider": "ollama", "config": {"model": "llama3.2:latest", "max_tokens": 250, "temperature": 0.5, "stream": True, "base_url": 'http://localhost:11434'}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "ollama", "config": {"model": "llama3.2:latest", "base_url": 'http://localhost:11434'}},
        }
    )

# PDF göstermek için bir fonksiyon ekle
def display_pdf(file):
    base64_pdf = base64.b64encode(file.read()).decode('utf-8')
    pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="400" type="application/pdf"></iframe>'
    st.markdown(pdf_display, unsafe_allow_html=True)

st.title("Llama 3.2 ile PDF ile Sohbet")
st.caption("Bu uygulama, Ollama ile yerel olarak çalışan Llama 3.2 kullanarak bir PDF ile sohbet etmenizi sağlar!")

# Veritabanı yolunu tanımla
db_path = tempfile.mkdtemp()

# Uygulama örneğini ve sohbet geçmişini saklamak için bir oturum durumu oluştur
if 'app' not in st.session_state:
    st.session_state.app = embedchain_bot(db_path)
if 'messages' not in st.session_state:
    st.session_state.messages = []

# PDF yükleme ve önizleme için kenar çubuğu
with st.sidebar:
    st.header("PDF Yükleme")
    pdf_file = st.file_uploader("Bir PDF dosyası yükleyin", type="pdf")

    if pdf_file:
        st.subheader("PDF Önizleme")
        display_pdf(pdf_file)
        
        if st.button("Bilgi Tabanına Ekle"):
            with st.spinner("PDF bilgi tabanına ekleniyor..."):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
                    f.write(pdf_file.getvalue())
                    st.session_state.app.add(f.name, data_type="pdf_file")
                os.remove(f.name)
            st.success(f"{pdf_file.name} bilgi tabanına eklendi!")

# Sohbet arayüzü
for i, msg in enumerate(st.session_state.messages):
    message(msg["content"], is_user=msg["role"] == "user", key=str(i))

if prompt := st.chat_input("PDF hakkında bir soru sorun"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    message(prompt, is_user=True)

    with st.spinner("Düşünüyor..."):
        response = st.session_state.app.chat(prompt)
        st.session_state.messages.append({"role": "assistant", "content": response})
        message(response)

# Sohbet geçmişini temizleme düğmesi
if st.button("Sohbet Geçmişini Temizle"):
    st.session_state.messages = []