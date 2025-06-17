import streamlit as st
import os
from mem0 import Memory
from multion.client import MultiOn
from openai import OpenAI

st.title("Bellekli AI Araştırma Ajanı 📚")

api_keys = {k: st.text_input(f"{k.capitalize()} API Anahtarı", type="password") for k in ['openai', 'multion']}

if all(api_keys.values()):
    os.environ['OPENAI_API_KEY'] = api_keys['openai']
    # Mem0'ı Qdrant ile başlat
    config = {
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "model": "gpt-4o-mini",
                "host": "localhost",
                "port": 6333,
            }
        },
    }
    memory, multion, openai_client = Memory.from_config(config), MultiOn(api_key=api_keys['multion']), OpenAI(api_key=api_keys['openai'])

    user_id = st.sidebar.text_input("Kullanıcı Adınızı Girin")
    #user_interests = st.text_area("Araştırma ilgi alanları ve geçmiş")

    search_query = st.text_input("Araştırma makalesi arama sorgusu")

    def process_with_gpt4(result):
        """arXiv arama sonucunu işleyerek yapılandırılmış markdown çıktısı üretir.

    Bu fonksiyon, arXiv'den bir arama sonucunu alır ve her makale hakkında detayları içeren
    markdown formatında bir tablo oluşturur. Tablo, makalenin başlığı, yazarları, kısa özeti
    ve arXiv'deki makale bağlantısı için sütunlar içerir.

    Args:
        result (str): Genellikle metin formatında olan arXiv'den ham arama sonucu.

    Returns:
        str: Makale detaylarını içeren markdown formatında bir tablo."""
        prompt = f"""
        Aşağıdaki arXiv arama sonucuna dayanarak, kullanıcılar tarafından okunabilir, düzgün yapılandırılmış bir markdown çıktısı sağlayın.
        Her makalenin bir başlığı, yazarları, özeti ve bağlantısı olmalıdır.
        Arama Sonucu: {result}
        Çıktı Formatı: Aşağıdaki sütunlara sahip tablo: [{{"title": "Makale Başlığı", "authors": "Yazar İsimleri", "abstract": "Kısa özet", "link": "arXiv bağlantısı"}}, ...]
        """
        response = openai_client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}], temperature=0.2)
        return response.choices[0].message.content

    if st.button('Makaleleri Ara'):
        with st.spinner('Arama ve İşleme...'):
            relevant_memories = memory.search(search_query, user_id=user_id, limit=3)
            prompt = f"arXiv makalelerini ara: {search_query}\nKullanıcı geçmişi: {' '.join(mem['text'] for mem in relevant_memories)}"
            result = process_with_gpt4(multion.browse(cmd=prompt, url="https://arxiv.org/"))
            st.markdown(result)

    if st.sidebar.button("Belleği Görüntüle"):
        st.sidebar.write("\n".join([f"- {mem['text']}" for mem in memory.get_all(user_id=user_id)]))

else:
    st.warning("Lütfen uygulamayı kullanmak için API anahtarlarınızı girin.")