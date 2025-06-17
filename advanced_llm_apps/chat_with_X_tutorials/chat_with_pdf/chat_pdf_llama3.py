# Gerekli kütüphaneleri içe aktar
import os
import tempfile
import streamlit as st
from embedchain import App

# embedchain_bot fonksiyonunu tanımla
def embedchain_bot(db_path):
    return App.from_config(
        config={
            "llm": {"provider": "ollama", "config": {"model": "llama3:instruct", "max_tokens": 250, "temperature": 0.5, "stream": True, "base_url": 'http://localhost:11434'}},
            "vectordb": {"provider": "chroma", "config": {"dir": db_path}},
            "embedder": {"provider": "ollama", "config": {"model": "llama3:instruct", "base_url": 'http://localhost:11434'}},
        }
    )

st.title("PDF ile Sohbet")
st.caption("Bu uygulama, Ollama ile yerel olarak çalışan Llama3 kullanarak bir PDF ile sohbet etmenizi sağlar!")

# PDF dosyasını saklamak için geçici bir dizin oluştur
db_path = tempfile.mkdtemp()
# embedchain App'in bir örneğini oluştur
app = embedchain_bot(db_path)

# Bir PDF dosyası yükle
pdf_file = st.file_uploader("Bir PDF dosyası yükleyin", type="pdf")

# Eğer bir PDF dosyası yüklendiyse, bilgi tabanına ekle
if pdf_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(pdf_file.getvalue())
        app.add(f.name, data_type="pdf_file")
    os.remove(f.name)
    st.success(f"{pdf_file.name} bilgi tabanına eklendi!")

# PDF hakkında bir soru sor
prompt = st.text_input("PDF hakkında bir soru sorun")
# Cevabı göster
if prompt:
    answer = app.chat(prompt)
    st.write(answer)