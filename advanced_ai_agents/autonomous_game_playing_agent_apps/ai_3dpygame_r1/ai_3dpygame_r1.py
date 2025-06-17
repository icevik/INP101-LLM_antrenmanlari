import streamlit as st
from openai import OpenAI
from agno.agent import Agent as AgnoAgent
from agno.models.openai import OpenAIChat as AgnoOpenAIChat
from langchain_openai import ChatOpenAI 
import asyncio
from browser_use import Browser

st.set_page_config(page_title="PyGame Kod Üreteci", layout="wide")

# Oturum durumunu başlat
if "api_keys" not in st.session_state:
    st.session_state.api_keys = {
        "deepseek": "",
        "openai": ""
    }

# API anahtarları için Streamlit kenar çubuğu
with st.sidebar:
    st.title("API Anahtarları Yapılandırması")
    st.session_state.api_keys["deepseek"] = st.text_input(
        "DeepSeek API Anahtarı",
        type="password",
        value=st.session_state.api_keys["deepseek"]
    )
    st.session_state.api_keys["openai"] = st.text_input(
        "OpenAI API Anahtarı",
        type="password",
        value=st.session_state.api_keys["openai"]
    )
    
    st.markdown("---")
    st.info("""
    📝 Nasıl Kullanılır:
    1. API anahtarlarınızı yukarıya girin
    2. PyGame görselleştirme sorgunuzu yazın
    3. Kodu almak için 'Kod Üret' düğmesine tıklayın
    4. Görselleştirmeyi oluşturmak için 'Görselleştirme Oluştur' düğmesine tıklayın:
       - Trinket.io PyGame düzenleyicisini açın
       - Üretilen kodu kopyalayıp yapıştırın
       - Otomatik olarak çalışmasını izleyin
    """)

# Ana Arayüz
st.title("🎮 DeepSeek R1 ile AI 3D Görselleştirici")
ornek_sorgu = "Fare konumundan 100 parçacık yayan ve klavye kontrollü rüzgar kuvvetlerine tepki veren bir parçacık sistemi simülasyonu oluştur"
sorgu = st.text_area(
    "PyGame sorgunuzu girin:",
    height=70,
    placeholder=f"örn: {ornek_sorgu}"
)

# Düğmeleri sütunlara böl
col1, col2 = st.columns(2)
kod_uret_btn = col1.button("Kod Üret")
goruntu_uret_btn = col2.button("Görselleştirme Oluştur")

if kod_uret_btn and sorgu:
    if not st.session_state.api_keys["deepseek"] or not st.session_state.api_keys["openai"]:
        st.error("Lütfen kenar çubuğunda her iki API anahtarını da girin")
        st.stop()

    # Deepseek istemcisini başlat
    deepseek_client = OpenAI(
        api_key=st.session_state.api_keys["deepseek"],
        base_url="https://api.deepseek.com"
    )

    system_prompt = """Sen Pygame ve Python konusunda uzman, oyun ve görselleştirme yapmada uzmanlaşmış bir uzmansın. 
    Akıl yürütme ve düşünme sürecinde, açık, özlü ve iyi biçimlendirilmiş Python kodunu akıl yürütmene dahil et. 
    Sağladığın kod için her zaman açıklamalar ekle."""

    try:
        # Deepseek'ten akıl yürütmeyi al
        with st.spinner("Çözüm üretiliyor..."):
            deepseek_response = deepseek_client.chat.completions.create(
                model="deepseek-reasoner",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": sorgu}
                ],
                max_tokens=1  
            )

        reasoning_content = deepseek_response.choices[0].message.reasoning_content
        print("\nDeepseek Akıl Yürütmesi:\n", reasoning_content)
        with st.expander("R1'in Akıl Yürütmesi"):      
            st.write(reasoning_content)

        # Claude ajanını başlat (PhiAgent kullanarak)
        openai_agent = AgnoAgent(
            model=AgnoOpenAIChat(
                id="gpt-4o",
                api_key=st.session_state.api_keys["openai"]
            ),
            show_tool_calls=True,
            markdown=True
        )

        # Kodu çıkar
        extraction_prompt = f"""Aşağıdaki içerikten SADECE Python kodunu çıkar, bu içerik bir pygame betiği oluşturmak için belirli bir sorgunun akıl yürütmesidir. 
        Açıklamalar veya markdown geri tırnakları olmadan SADECE ham kodu döndür:
        {reasoning_content}"""

        with st.spinner("Kod çıkarılıyor..."):
            code_response = openai_agent.run(extraction_prompt)
            extracted_code = code_response.content

        # Üretilen kodu oturum durumunda sakla
        st.session_state.generated_code = extracted_code
        
        # Kodu göster
        with st.expander("Üretilen PyGame Kodu", expanded=True):      
            st.code(extracted_code, language="python")
            
        st.success("Kod başarıyla üretildi! Çalıştırmak için 'Görselleştirme Oluştur' düğmesine tıklayın.")

    except Exception as e:
        st.error(f"Bir hata oluştu: {str(e)}")

elif goruntu_uret_btn:
    if "generated_code" not in st.session_state:
        st.warning("Lütfen görselleştirmeden önce önce kod üretin")
    else:
        async def run_pygame_on_trinket(code: str) -> None:
            browser = Browser()
            from browser_use import Agent 
            async with await browser.new_context() as context:
                model = ChatOpenAI(
                    model="gpt-4o", 
                    api_key=st.session_state.api_keys["openai"]
                )
                
                agent1 = Agent(
                    task='https://trinket.io/features/pygame adresine git, bu senin tek görevin.',
                    llm=model,
                    browser_context=context,
                )
                
                executor = Agent(
                    task='Yürütücü. Kullanıcının yazdığı kodu sağdaki çalıştır düğmesine tıklayarak yürüt.',
                    llm=model,
                    browser_context=context
                )

                coder = Agent(
                    task='Kodlayıcı. Görevin, kullanıcının kodu kod düzenleyicisine yazması için 10 saniye beklemek.',
                    llm=model,
                    browser_context=context
                )
                
                viewer = Agent(
                    task='İzleyici. Görevin, pygame penceresini 10 saniye boyunca izlemek.',
                    llm=model,
                    browser_context=context,
                )

                with st.spinner("Kod Trinket üzerinde çalıştırılıyor..."):
                    try:
                        await agent1.run()
                        await coder.run()
                        await executor.run()
                        await viewer.run()
                        st.success("Kod Trinket üzerinde çalışıyor!")
                    except Exception as e:
                        st.error(f"Trinket üzerinde kod çalıştırılırken hata oluştu: {str(e)}")
                        st.info("Kodu yukarıdan kopyalayıp Trinket üzerinde manuel olarak çalıştırabilirsiniz")

        # Saklanan kodla async fonksiyonu çalıştır
        asyncio.run(run_pygame_on_trinket(st.session_state.generated_code))

elif kod_uret_btn and not sorgu:
    st.warning("Lütfen kod üretmeden önce bir sorgu girin")