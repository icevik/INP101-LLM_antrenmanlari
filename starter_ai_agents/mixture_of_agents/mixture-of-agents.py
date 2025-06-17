import streamlit as st
import asyncio
import os
import time
from together import AsyncTogether, Together

# Streamlit sayfa yapılandırması (mobil optimizasyon için)
st.set_page_config(
    page_title="Mixture-of-Agents LLM",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS ile mobil optimizasyon
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .model-response {
        border: 1px solid #ddd;
        border-radius: 5px;
        padding: 10px;
        margin: 5px 0;
    }
    .error-message {
        color: #ff4444;
        font-weight: bold;
    }
    .success-message {
        color: #44ff44;
        font-weight: bold;
    }
    @media (max-width: 768px) {
        .stTextInput > div > div > input {
            font-size: 16px;
        }
        .stButton > button {
            width: 100%;
            height: 3rem;
            font-size: 18px;
        }
    }
</style>
""", unsafe_allow_html=True)

# Streamlit uygulamasını ayarla
st.markdown('<h1 class="main-header">🤖 Mixture-of-Agents LLM Uygulaması</h1>', unsafe_allow_html=True)

# Session state'i başlat
if 'responses' not in st.session_state:
    st.session_state.responses = []
if 'last_question' not in st.session_state:
    st.session_state.last_question = ""

# Kullanıcıdan API anahtarını al
together_api_key = st.text_input(
    "🔑 Together API Anahtarınızı girin:", 
    type="password",
    help="Together AI hesabınızdan API anahtarınızı alabilirsiniz."
)

if together_api_key:
    try:
        os.environ["TOGETHER_API_KEY"] = together_api_key
        client = Together(api_key=together_api_key)
        async_client = AsyncTogether(api_key=together_api_key)
        
        st.success("✅ API anahtarı başarıyla ayarlandı!")

        # Modelleri tanımla
        reference_models = [
            "Qwen/Qwen2-72B-Instruct",
            "Qwen/Qwen1.5-72B-Chat", 
            "mistralai/Mixtral-8x22B-Instruct-v0.1",
            "databricks/dbrx-instruct",
        ]
        aggregator_model = "mistralai/Mixtral-8x22B-Instruct-v0.1"

        # Toplayıcı sistem promptunu tanımla
        aggregator_system_prompt = """Size çeşitli açık kaynaklı modellerden gelen yanıtlar sunuldu. Göreviniz, bu yanıtları tek bir yüksek kaliteli yanıta sentezlemektir. Bu yanıtlardaki bilgileri eleştirel bir şekilde değerlendirmeniz çok önemlidir, çünkü bazıları yanlı veya yanlış olabilir. Yanıtınız, verilen cevapları basitçe tekrarlamak yerine, talimata rafine, doğru ve kapsamlı bir yanıt sunmalıdır. Yanıtınızın iyi yapılandırılmış, tutarlı ve en yüksek doğruluk ve güvenilirlik standartlarına uygun olduğundan emin olun. Türkçe yanıt verin. Modellerden gelen yanıtlar:"""

        # Kullanıcı girdisini al
        user_prompt = st.text_area(
            "💬 Sorunuzu girin:",
            height=100,
            placeholder="Örnek: Yapay zeka teknolojisinin geleceği hakkında ne düşünüyorsunuz?"
        )

        # Gelişmiş parametreler
        with st.expander("⚙️ Gelişmiş Ayarlar"):
            col1, col2 = st.columns(2)
            with col1:
                temperature = st.slider("Yaratıcılık (Temperature)", 0.0, 1.0, 0.7, 0.1)
                max_tokens = st.slider("Maksimum Token", 256, 2048, 512, 64)
            with col2:
                show_individual = st.checkbox("Bireysel yanıtları göster", True)
                show_timing = st.checkbox("Süre bilgisini göster", False)

        async def run_llm(model):
            """Tek bir LLM çağrısını referans modelle çalıştır."""
            try:
                start_time = time.time()
                response = await async_client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": user_prompt}],
                    temperature=temperature,
                    max_tokens=max_tokens,
                )
                end_time = time.time()
                return model, response.choices[0].message.content, end_time - start_time
            except Exception as e:
                return model, f"❌ Hata: {str(e)}", 0

        async def main():
            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            status_text.text("🔄 Modeller çalıştırılıyor...")
            progress_bar.progress(20)
            
            # Paralel model çağrıları
            results = await asyncio.gather(*[run_llm(model) for model in reference_models])
            progress_bar.progress(60)
            
            # Bireysel model yanıtlarını göster
            if show_individual:
                st.subheader("🔍 Bireysel Model Yanıtları:")
                for model, response, duration in results:
                    model_name = model.split('/')[-1]
                    timing_info = f" ({duration:.2f}s)" if show_timing else ""
                    with st.expander(f"🤖 {model_name}{timing_info}"):
                        if response.startswith("❌"):
                            st.error(response)
                        else:
                            st.write(response)
            
            progress_bar.progress(80)
            status_text.text("🔄 Yanıtlar birleştiriliyor...")
            
            # Başarılı yanıtları filtrele
            successful_responses = [response for _, response, _ in results if not response.startswith("❌")]
            
            if not successful_responses:
                st.error("❌ Hiçbir modelden başarılı yanıt alınamadı. Lütfen tekrar deneyin.")
                progress_bar.empty()
                status_text.empty()
                return
            
            # Yanıtları topla
            st.subheader("🎯 Toplanmış Yanıt:")
            try:
                finalStream = client.chat.completions.create(
                    model=aggregator_model,
                    messages=[
                        {"role": "system", "content": aggregator_system_prompt},
                        {"role": "user", "content": "\n\n---\n\n".join(successful_responses)},
                    ],
                    stream=True,
                    temperature=0.3,  # Toplama için daha düşük temperature
                    max_tokens=max_tokens * 2,  # Toplama için daha fazla token
                )
                
                # Toplanmış yanıtı göster
                response_container = st.empty()
                full_response = ""
                for chunk in finalStream:
                    content = chunk.choices[0].delta.content or ""
                    full_response += content
                    response_container.markdown(full_response + "▌")
                response_container.markdown(full_response)
                
                # Session state'e kaydet
                st.session_state.responses.append({
                    'question': user_prompt,
                    'answer': full_response,
                    'timestamp': time.strftime("%Y-%m-%d %H:%M:%S")
                })
                
                progress_bar.progress(100)
                status_text.text("✅ Tamamlandı!")
                time.sleep(1)
                progress_bar.empty()
                status_text.empty()
                
            except Exception as e:
                st.error(f"❌ Toplama sırasında hata oluştu: {str(e)}")
                progress_bar.empty()
                status_text.empty()

        # Ana buton ve işlev
        col1, col2 = st.columns([3, 1])
        with col1:
            if st.button("🚀 Yanıt Al", type="primary"):
                if user_prompt.strip():
                    if user_prompt != st.session_state.last_question:
                        st.session_state.last_question = user_prompt
                        asyncio.run(main())
                    else:
                        st.warning("⚠️ Aynı soruyu tekrar soruyorsunuz. Farklı bir soru deneyin.")
                else:
                    st.warning("⚠️ Lütfen bir soru girin.")
        
        with col2:
            if st.button("🗑️ Temizle"):
                st.session_state.responses = []
                st.session_state.last_question = ""
                st.rerun()

        # Geçmiş yanıtlar
        if st.session_state.responses:
            st.subheader("📚 Geçmiş Sorular ve Yanıtlar:")
            for i, item in enumerate(reversed(st.session_state.responses[-5:])):  # Son 5 yanıt
                with st.expander(f"Soru {len(st.session_state.responses)-i}: {item['question'][:50]}... ({item['timestamp']})"):
                    st.write("**Soru:**", item['question'])
                    st.write("**Yanıt:**", item['answer'])

    except Exception as e:
        st.error(f"❌ API anahtarı ayarlanırken hata oluştu: {str(e)}")

else:
    st.warning("⚠️ Uygulamayı kullanmak için lütfen Together API anahtarınızı girin.")
    st.info("💡 Together AI hesabı oluşturmak için: https://together.ai/")

# Uygulama hakkında bilgi ekle
st.sidebar.title("ℹ️ Bu uygulama hakkında")
st.sidebar.write(
    "Bu uygulama, tek bir soruyu yanıtlamak için birden fazla Dil Modeli (LLM) kullanarak bir Mixture-of-Agents yaklaşımını gösterir."
)

st.sidebar.subheader("🔄 Nasıl çalışır:")
st.sidebar.markdown(
    """
    1. **Paralel İşleme**: Sorunuz 4 farklı modele eş zamanlı gönderilir:
        - 🧠 Qwen2-72B-Instruct
        - 🧠 Qwen1.5-72B-Chat  
        - 🧠 Mixtral-8x22B-Instruct
        - 🧠 DBRX-Instruct
    2. **Bireysel Yanıtlar**: Her model kendi perspektifini sunar
    3. **Akıllı Sentez**: Mixtral toplayıcı model tüm yanıtları analiz eder
    4. **Final Yanıt**: Toplanmış, rafine edilmiş yanıt gösterilir
    """
)

st.sidebar.subheader("✨ Avantajlar:")
st.sidebar.markdown(
    """
    - 🎯 **Daha Doğru**: Çoklu model doğrulaması
    - 🔍 **Kapsamlı**: Farklı bakış açıları
    - ⚡ **Hızlı**: Paralel işleme
    - 🛡️ **Güvenilir**: Hata filtreleme
    """
)

st.sidebar.write(
    "Bu yaklaşım, birden fazla AI modelinden yararlanarak daha kapsamlı ve dengeli bir yanıt sağlar."
)

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**Geliştirici:** KNOWHY AI Assistant")
st.sidebar.markdown("**Versiyon:** 2.0")