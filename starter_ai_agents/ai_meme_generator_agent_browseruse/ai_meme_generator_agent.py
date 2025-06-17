import asyncio
import streamlit as st
from browser_use import Agent, SystemPrompt
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
import re

async def generate_meme(query: str, model_choice: str, api_key: str) -> None:
    # Kullanıcı seçimine göre uygun LLM'i başlat
    if model_choice == "Claude":
        llm = ChatAnthropic(
            model="claude-3-5-sonnet-20241022",
            api_key=api_key
        )
    elif model_choice == "Deepseek":
        llm = ChatOpenAI(
            base_url='https://api.deepseek.com/v1',
            model='deepseek-chat',
            api_key=api_key,
            temperature=0.3
        )
    else:  # OpenAI
        llm = ChatOpenAI(
            model="gpt-4o",
            api_key=api_key,
            temperature=0.0
        )

    task_description = (
        "Sen bir meme üretme uzmanısın. Sana bir sorgu verilecek ve bunun için bir meme üretmen gerekiyor.\n"
        "1. https://imgflip.com/memetemplates adresine git \n"
        "2. Ortadaki Arama çubuğuna tıkla ve bu sorguda SADECE BİR ANA EYLEM FİİLİ ara (örneğin 'zorbalık', 'gülmek', 'ağlamak'): '{0}'\n"
        "3. Meme konusuna metaforik olarak uyan herhangi bir meme şablonunu seç: '{0}'\n"
        "   altındaki 'Başlık Ekle' düğmesine tıklayarak\n"
        "4. '{0}' ile ilgili bir Üst Metin (kurulum/bağlam) ve Alt Metin (punchline/sonuç) yaz.\n" 
        "5. Önizlemeyi kontrol et, komik ve anlamlı bir meme olduğundan emin ol. Gerekirse metni doğrudan ayarla. \n"
        "6. Meme ve üzerindeki metne bak, eğer mantıklı değilse, lütfen metin kutularını farklı metinlerle doldurarak tekrar dene. \n"
        "7. Meme oluşturmak için 'Meme oluştur' düğmesine tıkla\n"
        "8. Görüntü bağlantısını kopyala ve çıktı olarak ver\n"
    ).format(query)

    agent = Agent(
        task=task_description,
        llm=llm,
        max_actions_per_step=5,
        max_failures=25,
        use_vision=(model_choice != "Deepseek")
    )

    history = await agent.run()
    
    # Ajan geçmişinden sonucu çıkar
    final_result = history.final_result()
    
    # Sonuçta meme URL'sini bulmak için regex kullan
    url_match = re.search(r'https://imgflip\.com/i/(\w+)', final_result)
    if url_match:
        meme_id = url_match.group(1)
        return f"https://i.imgflip.com/{meme_id}.jpg"
    return None

def main():
    # Özel CSS stilleri


    st.title("🥸 AI Meme Oluşturucu Ajan - Tarayıcı Kullanımı")
    st.info("Bu AI tarayıcı ajanı, tarayıcı kullanımı ile girdiğinize göre memeler oluşturmak için tarayıcı otomasyonu yapar. Lütfen API anahtarınızı girin ve oluşturmak istediğiniz memeyi açıklayın.")
    
    # Kenar çubuğu yapılandırması
    with st.sidebar:
        st.markdown('<p class="sidebar-header">⚙️ Model Yapılandırması</p>', unsafe_allow_html=True)
        
        # Model seçimi
        model_choice = st.selectbox(
            "AI Modelini Seçin",
            ["Claude", "Deepseek", "OpenAI"],
            index=0,
            help="Meme oluşturmak için hangi LLM'i kullanacağınızı seçin"
        )
        
        # Model seçimine göre API anahtarı girişi
        api_key = ""
        if model_choice == "Claude":
            api_key = st.text_input("Claude API Anahtarı", type="password", 
                                  help="API anahtarınızı https://console.anthropic.com adresinden alın")
        elif model_choice == "Deepseek":
            api_key = st.text_input("Deepseek API Anahtarı", type="password",
                                  help="API anahtarınızı https://platform.deepseek.com adresinden alın")
        else:
            api_key = st.text_input("OpenAI API Anahtarı", type="password",
                                  help="API anahtarınızı https://platform.openai.com adresinden alın")

    # Ana içerik alanı
    st.markdown('<p class="header-text">🎨 Meme Konseptinizi Açıklayın</p>', unsafe_allow_html=True)
    
    query = st.text_input(
        "Meme Fikri Girişi",
        placeholder="Örnek: 'Ilya'nın SSI'si, OpenAI vs Deepseek tartışmasına sessizce bakarken ASI üzerinde çalışmaya devam ediyor'",
        label_visibility="collapsed"
    )

    if st.button("Meme Oluştur 🚀"):
        if not api_key:
            st.warning(f"Lütfen {model_choice} API anahtarını girin")
            st.stop()
        if not query:
            st.warning("Lütfen bir meme fikri girin")
            st.stop()

        with st.spinner(f"🧠 {model_choice} memenizi oluşturuyor..."):
            try:
                meme_url = asyncio.run(generate_meme(query, model_choice, api_key))
                
                if meme_url:
                    st.success("✅ Meme Başarıyla Oluşturuldu!")
                    st.image(meme_url, caption="Oluşturulan Meme Önizlemesi", use_container_width=True)
                    st.markdown(f"""
                        **Doğrudan Bağlantı:** [ImgFlip'te Aç]({meme_url})  
                        **Gömme URL'si:** `{meme_url}`
                    """)
                else:
                    st.error("❌ Meme oluşturulamadı. Lütfen farklı bir prompt ile tekrar deneyin.")
                    
            except Exception as e:
                st.error(f"Hata: {str(e)}")
                st.info("💡 OpenAI kullanıyorsanız, hesabınızın GPT-4o erişimine sahip olduğundan emin olun")

if __name__ == '__main__':
    main()