import streamlit as st
from openai import OpenAI
from mem0 import Memory
import os
import json
from datetime import datetime, timedelta

# Streamlit Uygulamasını Ayarla
st.title("Hafızalı AI Müşteri Destek Asistanı 🛒")
st.caption("Geçmiş etkileşimlerinizi hatırlayan bir müşteri destek asistanıyla sohbet edin.")

# OpenAI API anahtarını ayarla
openai_api_key = st.text_input("OpenAI API Anahtarını Girin", type="password")

if openai_api_key:
    os.environ['OPENAI_API_KEY'] = openai_api_key

    class CustomerSupportAIAgent:
        def __init__(self):
            # Mem0'ı Qdrant vektör deposu ile başlat
            config = {
                "vector_store": {
                    "provider": "qdrant",
                    "config": {
                        "host": "localhost",
                        "port": 6333,
                    }
                },
            }
            try:
                self.memory = Memory.from_config(config)
            except Exception as e:
                st.error(f"Bellek başlatılamadı: {e}")
                st.stop()  # Bellek başlatma başarısız olursa yürütmeyi durdur

            self.client = OpenAI()
            self.app_id = "musteri-destek"

        def handle_query(self, query, user_id=None):
            try:
                # İlgili anıları ara
                relevant_memories = self.memory.search(query=query, user_id=user_id)
                
                # İlgili anılardan bağlam oluştur
                context = "İlgili geçmiş bilgiler:\n"
                if relevant_memories and "results" in relevant_memories:
                    for memory in relevant_memories["results"]:
                        if "memory" in memory:
                            context += f"- {memory['memory']}\n"

                # OpenAI kullanarak yanıt oluştur
                full_prompt = f"{context}\nMüşteri: {query}\nDestek Asistanı:"
                response = self.client.chat.completions.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": "Sen TechGadgets.com için bir müşteri destek AI asistanısın, bir online elektronik mağazası."},
                        {"role": "user", "content": full_prompt}
                    ]
                )
                answer = response.choices[0].message.content

                # Sorguyu ve yanıtı belleğe ekle
                self.memory.add(query, user_id=user_id, metadata={"app_id": self.app_id, "role": "user"})
                self.memory.add(answer, user_id=user_id, metadata={"app_id": self.app_id, "role": "assistant"})

                return answer
            except Exception as e:
                st.error(f"Sorgu işlenirken bir hata oluştu: {e}")
                return "Üzgünüm, bir hata oluştu. Lütfen daha sonra tekrar deneyin."

        def get_memories(self, user_id=None):
            try:
                # Bir kullanıcı için tüm anıları al
                return self.memory.get_all(user_id=user_id)
            except Exception as e:
                st.error(f"Anılar alınamadı: {e}")
                return None

        def generate_synthetic_data(self, user_id: str) -> dict | None:
            try:
                today = datetime.now()
                order_date = (today - timedelta(days=10)).strftime("%B %d, %Y")
                expected_delivery = (today + timedelta(days=2)).strftime("%B %d, %Y")

                prompt = f"""TechGadgets.com müşterisi için {user_id} ID'li detaylı bir müşteri profili ve sipariş geçmişi oluştur. Şunları içermeli:
                1. Müşteri adı ve temel bilgiler
                2. Yüksek kaliteli bir elektronik cihaz için son sipariş ({order_date} tarihinde verildi, {expected_delivery} tarihine kadar teslim edilecek)
                3. Sipariş detayları (ürün, fiyat, sipariş numarası)
                4. Müşterinin teslimat adresi
                5. Geçen yıldan 2-3 önceki sipariş
                6. Bu siparişlerle ilgili 2-3 müşteri hizmetleri etkileşimi
                7. Alışveriş davranışlarındaki tercihler veya kalıplar

                Çıktıyı JSON nesnesi olarak biçimlendir."""

                response = self.client.chat.completions.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": "Sen gerçekçi müşteri profilleri ve sipariş geçmişleri oluşturan bir veri üretme AI'sın. Her zaman geçerli JSON ile yanıt ver."},
                        {"role": "user", "content": prompt}
                    ]
                )

                customer_data = json.loads(response.choices[0].message.content)

                # Üretilen verileri belleğe ekle
                for key, value in customer_data.items():
                    if isinstance(value, list):
                        for item in value:
                            self.memory.add(
                                json.dumps(item), 
                                user_id=user_id, 
                                metadata={"app_id": self.app_id, "role": "system"}
                            )
                    else:
                        self.memory.add(
                            f"{key}: {json.dumps(value)}", 
                            user_id=user_id, 
                            metadata={"app_id": self.app_id, "role": "system"}
                        )

                return customer_data
            except Exception as e:
                st.error(f"Sentetik veri oluşturulamadı: {e}")
                return None

    # CustomerSupportAIAgent'ı başlat
    support_agent = CustomerSupportAIAgent()

    # Müşteri ID'si ve bellek görünümü için kenar çubuğu
    st.sidebar.title("Müşteri ID'nizi Girin:")
    previous_customer_id = st.session_state.get("previous_customer_id", None)
    customer_id = st.sidebar.text_input("Müşteri ID'nizi Girin")

    if customer_id != previous_customer_id:
        st.session_state.messages = []
        st.session_state.previous_customer_id = customer_id
        st.session_state.customer_data = None

    # Sentetik veri oluşturma düğmesi ekle
    if st.sidebar.button("Sentetik Veri Oluştur"):
        if customer_id:
            with st.spinner("Müşteri verisi oluşturuluyor..."):
                st.session_state.customer_data = support_agent.generate_synthetic_data(customer_id)
            if st.session_state.customer_data:
                st.sidebar.success("Sentetik veri başarıyla oluşturuldu!")
            else:
                st.sidebar.error("Sentetik veri oluşturulamadı.")
        else:
            st.sidebar.error("Lütfen önce bir müşteri ID'si girin.")

    if st.sidebar.button("Müşteri Profilini Görüntüle"):
        if st.session_state.customer_data:
            st.sidebar.json(st.session_state.customer_data)
        else:
            st.sidebar.info("Henüz müşteri verisi oluşturulmadı. Önce 'Sentetik Veri Oluştur' düğmesine tıklayın.")

    if st.sidebar.button("Bellek Bilgisini Görüntüle"):
        if customer_id:
            memories = support_agent.get_memories(user_id=customer_id)
            if memories:
                st.sidebar.write(f"**{customer_id}** müşterisi için bellek:")
                if memories and "results" in memories:
                    for memory in memories["results"]:
                        if "memory" in memory:
                            st.write(f"- {memory['memory']}")
            else:
                st.sidebar.info("Bu müşteri ID'si için bellek bulunamadı.")
        else:
            st.sidebar.error("Bellek bilgisini görüntülemek için lütfen bir müşteri ID'si girin.")

    # Sohbet geçmişini başlat
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Sohbet geçmişini görüntüle
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Kullanıcı girişini kabul et
    query = st.chat_input("Size nasıl yardımcı olabilirim?")

    if query and customer_id:
        # Kullanıcı mesajını sohbet geçmişine ekle
        st.session_state.messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)

        # Yanıt oluştur ve görüntüle
        with st.spinner("Yanıt oluşturuluyor..."):
            answer = support_agent.handle_query(query, user_id=customer_id)

        # Asistan yanıtını sohbet geçmişine ekle
        st.session_state.messages.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.markdown(answer)

    elif not customer_id:
        st.error("Sohbete başlamak için lütfen bir müşteri ID'si girin.")

else:
    st.warning("Müşteri destek asistanını kullanmak için lütfen OpenAI API anahtarınızı girin.")