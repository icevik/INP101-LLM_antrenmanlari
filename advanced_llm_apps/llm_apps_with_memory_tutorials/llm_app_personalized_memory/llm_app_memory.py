import os
import streamlit as st
from mem0 import Memory
from openai import OpenAI

st.title("Hafızalı LLM Uygulaması 🧠")
st.caption("Her kullanıcının seçimlerini ve ilgi alanlarını hatırlayan kişiselleştirilmiş hafıza katmanına sahip LLM uygulaması")

openai_api_key = st.text_input("OpenAI API Anahtarını Girin", type="password")
os.environ["OPENAI_API_KEY"] = openai_api_key

if openai_api_key:
    # OpenAI istemcisini başlat
    client = OpenAI(api_key=openai_api_key)

    # Mem0'ı Qdrant ile başlat
    config = {
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "collection_name": "llm_app_memory",
                "host": "localhost",
                "port": 6333,
            }
        },
    }

    memory = Memory.from_config(config)

    user_id = st.text_input("Kullanıcı Adınızı Girin")

    prompt = st.text_input("ChatGPT'ye Sorun")

    if st.button('LLM ile Sohbet Et'):
        with st.spinner('Aranıyor...'):
            relevant_memories = memory.search(query=prompt, user_id=user_id)
            # İlgili anıları içeren bağlamı hazırla
            context = "İlgili geçmiş bilgiler:\n"

            for mem in relevant_memories:
                context += f"- {mem['text']}\n"
                
            # Tam istemi hazırla
            full_prompt = f"{context}\nİnsan: {prompt}\nAI:"

            # GPT-4'ten yanıt al
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "Geçmiş konuşmalara erişimi olan yardımcı bir asistansınız."},
                    {"role": "user", "content": full_prompt}
                ]
            )
            
            answer = response.choices[0].message.content

            st.write("Yanıt: ", answer)

            # AI yanıtını hafızaya ekle
            memory.add(answer, user_id=user_id)


    # Hafıza bilgisini göstermek için kenar çubuğu seçeneği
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