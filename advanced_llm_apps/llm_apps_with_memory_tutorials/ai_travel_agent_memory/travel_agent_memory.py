import streamlit as st
from openai import OpenAI
from mem0 import Memory

# Streamlit Uygulamasını Ayarla
st.title("Hafızalı AI Seyahat Asistanı 🧳")
st.caption("Tercihlerinizi ve geçmiş etkileşimlerinizi hatırlayan bir seyahat asistanıyla sohbet edin.")

# OpenAI API anahtarını ayarla
openai_api_key = st.text_input("OpenAI API Anahtarını Girin", type="password")

if openai_api_key:
    # OpenAI istemcisini başlat
    client = OpenAI(api_key=openai_api_key)

    # Mem0'ı Qdrant ile başlat
    config = {
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "host": "localhost",
                "port": 6333,
            }
        },
    }
    memory = Memory.from_config(config)

    # Kullanıcı adı ve hafıza görünümü için kenar çubuğu
    st.sidebar.title("Kullanıcı adınızı girin:")
    previous_user_id = st.session_state.get("previous_user_id", None)
    user_id = st.sidebar.text_input("Kullanıcı Adınızı Girin")

    if user_id != previous_user_id:
        st.session_state.messages = []
        st.session_state.previous_user_id = user_id

    # Hafızayı göstermek için kenar çubuğu seçeneği
    st.sidebar.title("Hafıza Bilgisi")
    if st.button("Hafızamı Görüntüle"):
        memories = memory.get_all(user_id=user_id)
        if memories and "results" in memories:
            st.write(f"**{user_id}** için hafıza geçmişi:")
            for mem in memories["results"]:
                if "memory" in mem:
                    st.write(f"- {mem['memory']}")
        else:
            st.sidebar.info("Bu kullanıcı ID'si için öğrenme geçmişi bulunamadı.")
    else:
        st.sidebar.error("Lütfen hafıza bilgilerini görüntülemek için bir kullanıcı adı girin.")

    # Sohbet geçmişini başlat
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Sohbet geçmişini görüntüle
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Kullanıcı girişini kabul et
    prompt = st.chat_input("Nereye seyahat etmek istersiniz?")

    if prompt and user_id:
        # Kullanıcı mesajını sohbet geçmişine ekle
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # İlgili anıları al
        relevant_memories = memory.search(query=prompt, user_id=user_id)
        context = "İlgili geçmiş bilgiler:\n"
        if relevant_memories and "results" in relevant_memories:
            for memory in relevant_memories["results"]:
                if "memory" in memory:
                    context += f"- {memory['memory']}\n"

        # Tam istemi hazırla
        full_prompt = f"{context}\nİnsan: {prompt}\nAI:"

        # Yanıt oluştur
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "Geçmiş konuşmalara erişimi olan bir seyahat asistanısınız."},
                {"role": "user", "content": full_prompt}
            ]
        )
        answer = response.choices[0].message.content

        # Asistan yanıtını sohbet geçmişine ekle
        st.session_state.messages.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.markdown(answer)

        # Kullanıcı sorgusunu ve AI yanıtını hafızaya kaydet
        memory.add(prompt, user_id=user_id, metadata={"role": "user"})
        memory.add(answer, user_id=user_id, metadata={"role": "assistant"})
    elif not user_id:
        st.error("Lütfen sohbete başlamak için bir kullanıcı adı girin.")
