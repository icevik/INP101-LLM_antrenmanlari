import streamlit as st
from mem0 import Memory
from openai import OpenAI
import os
from litellm import completion

st.title("Paylaşımlı Bellekli Çoklu-LLM Uygulaması 🧠")
st.caption("Birden fazla kullanıcı ve LLM arasında her kullanıcının seçimlerini ve ilgi alanlarını hatırlayan kişiselleştirilmiş bellek katmanına sahip LLM Uygulaması")

openai_api_key = st.text_input("OpenAI API Anahtarını Girin", type="password")
anthropic_api_key = st.text_input("Anthropic API Anahtarını Girin", type="password")

if openai_api_key and anthropic_api_key:
    os.environ["ANTHROPIC_API_KEY"] = anthropic_api_key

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

    user_id = st.sidebar.text_input("Kullanıcı Adınızı Girin")
    llm_choice = st.sidebar.radio("LLM Seçin", ('OpenAI GPT-4o', 'Claude Sonnet 3.5'))

    if llm_choice == 'OpenAI GPT-4o':
        client = OpenAI(api_key=openai_api_key)
    elif llm_choice == 'Claude Sonnet 3.5':
        config = {
            "llm": {
                "provider": "litellm",
                "config": {
                    "model": "claude-3-5-sonnet-20240620",
                    "temperature": 0.5,
                    "max_tokens": 2000,
                }
            }
        }
        client = Memory.from_config(config)

    prompt = st.text_input("LLM'e Soru Sorun")

    if st.button('LLM ile Sohbet Et'):
        with st.spinner('Aranıyor...'):
            relevant_memories = memory.search(query=prompt, user_id=user_id)
            context = "İlgili geçmiş bilgiler:\n"
            if relevant_memories and "results" in relevant_memories:
                for memory in relevant_memories["results"]:
                    if "memory" in memory:
                        context += f"- {memory['memory']}\n"
                
            full_prompt = f"{context}\nİnsan: {prompt}\nYapay Zeka:"

            if llm_choice == 'OpenAI GPT-4o':
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {"role": "system", "content": "Geçmiş konuşmalara erişimi olan yardımcı bir asistansınız."},
                        {"role": "user", "content": full_prompt}
                    ]
                )
                answer = response.choices[0].message.content
            elif llm_choice == 'Claude Sonnet 3.5':
                messages=[
                        {"role": "system", "content": "Geçmiş konuşmalara erişimi olan yardımcı bir asistansınız."},
                        {"role": "user", "content": full_prompt}
                    ]
                response = completion(model="claude-3-5-sonnet-20240620", messages=messages)
                answer = response.choices[0].message.content
            st.write("Cevap: ", answer)

            memory.add(answer, user_id=user_id)

    # Bellek bilgilerini göstermek için kenar çubuğu seçeneği
    st.sidebar.title("Bellek Bilgisi")
    if st.button("Belleğimi Görüntüle"):
            memories = memory.get_all(user_id=user_id)
            if memories and "results" in memories:
                st.write(f"**{user_id}** için bellek geçmişi:")
                for mem in memories["results"]:
                    if "memory" in mem:
                        st.write(f"- {mem['memory']}")
            else:
                st.sidebar.info("Bu kullanıcı ID'si için öğrenme geçmişi bulunamadı.")