import streamlit as st
from mem0 import Memory
from litellm import completion

# Bellek Yapılandırması
config = {
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "collection_name": "yerel-chatgpt-bellek",
            "host": "localhost",
            "port": 6333,
            "embedding_model_dims": 768,
        },
    },
    "llm": {
        "provider": "ollama",
        "config": {
            "model": "llama3.1:latest",
            "temperature": 0,
            "max_tokens": 8000,
            "ollama_base_url": "http://localhost:11434",  # URL'nin doğru olduğundan emin olun
        },
    },
    "embedder": {
        "provider": "ollama",
        "config": {
            "model": "nomic-embed-text:latest",
            # Alternatif olarak "snowflake-arctic-embed:latest" kullanabilirsiniz
            "ollama_base_url": "http://localhost:11434",
        },
    },
    "version": "v1.1"
}

st.title("Llama 3.1 ile Kişisel Bellekli Yerel ChatGPT 🧠")
st.caption("Her kullanıcı kendi kişiselleştirilmiş bellek alanına sahip!")

# Sohbet geçmişi ve önceki kullanıcı kimliği için oturum durumunu başlat
if "messages" not in st.session_state:
    st.session_state.messages = []
if "previous_user_id" not in st.session_state:
    st.session_state.previous_user_id = None

# Kullanıcı kimlik doğrulaması için kenar çubuğu
with st.sidebar:
    st.title("Kullanıcı Ayarları")
    user_id = st.text_input("Kullanıcı Adınızı Girin", key="user_id")
    
    # Kullanıcı kimliğinin değişip değişmediğini kontrol et
    if user_id != st.session_state.previous_user_id:
        st.session_state.messages = []  # Sohbet geçmişini temizle
        st.session_state.previous_user_id = user_id  # Önceki kullanıcı kimliğini güncelle
    
    if user_id:
        st.success(f"Giriş yapıldı: {user_id}")
        
        # Yapılandırma ile Belleği başlat
        m = Memory.from_config(config)
        
        # Bellek görüntüleme bölümü
        st.header("Bellek Bağlamı")
        if st.button("Belleğimi Görüntüle"):
            memories = m.get_all(user_id=user_id)
            if memories and "results" in memories:
                st.write(f"**{user_id}** için bellek geçmişi:")
                for memory in memories["results"]:
                    if "memory" in memory:
                        st.write(f"- {memory['memory']}")

# Ana sohbet arayüzü
if user_id:  # Kullanıcı "giriş yapmışsa" sohbet arayüzünü göster
    # Sohbet geçmişini göster
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Kullanıcı girişi
    if prompt := st.chat_input("Mesajınız nedir?"):
        # Kullanıcı mesajını sohbet geçmişine ekle
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Kullanıcı mesajını göster
        with st.chat_message("user"):
            st.markdown(prompt)

        # Belleğe ekle
        m.add(prompt, user_id=user_id)
        
        # Bellekten bağlam al
        memories = m.get_all(user_id=user_id)
        context = ""
        if memories and "results" in memories:
            for memory in memories["results"]:
                if "memory" in memory:
                    context += f"- {memory['memory']}\n"

        # Asistan yanıtını oluştur
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            
            # Yanıtı akışla
            try:
                response = completion(
                    model="ollama/llama3.1:latest",
                    messages=[
                        {"role": "system", "content": "Geçmiş konuşmalara erişimi olan yardımcı bir asistansınız. Kişiselleştirilmiş yanıtlar vermek için sağlanan bağlamı kullanın."},
                        {"role": "user", "content": f"{user_id} ile önceki konuşmalardan bağlam: {context}\nMevcut mesaj: {prompt}"}
                    ],
                    api_base="http://localhost:11434",
                    stream=True
                )
                
                # Akış yanıtını işle
                for chunk in response:
                    if hasattr(chunk, 'choices') and len(chunk.choices) > 0:
                        content = chunk.choices[0].delta.get('content', '')
                        if content:
                            full_response += content
                            message_placeholder.markdown(full_response + "▌")
                
                # Son güncelleme
                message_placeholder.markdown(full_response)
            except Exception as e:
                st.error(f"Yanıt oluşturulurken hata: {str(e)}")
                full_response = "Üzgünüm, yanıt oluşturulurken bir hata oluştu."
                message_placeholder.markdown(full_response)

        # Asistan yanıtını sohbet geçmişine ekle
        st.session_state.messages.append({"role": "assistant", "content": full_response})
        
        # Yanıtı belleğe ekle
        m.add(f"Asistan: {full_response}", user_id=user_id)

else:
    st.info("👈 Sohbete başlamak için lütfen kenar çubuğundan kullanıcı adınızı girin!")