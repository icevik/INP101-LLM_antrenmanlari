import streamlit as st
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
import os

# GPT-4 modelini başlat
gpt4_model = None

def create_article_crew(topic):
    """Verilen bir konu hakkında araştırma yapan, yazan ve düzenleyen bir ajan ekibi oluşturur.

    Bu fonksiyon, bir araştırmacı, bir yazar ve bir editörden oluşan bir ekip kurar. 
    Her ajan, iyi araştırılmış, iyi yazılmış ve düzeltilmiş bir makale üretmek için belirli bir görevle görevlendirilir. 
    Makale, markdown standartları kullanılarak biçimlendirilir.

    Args:
        topic (str): Makalenin temel alacağı konu.

    Returns:
        Crew: Makaleyi tamamlamak için gerekli ajanları ve görevleri içeren bir ekip nesnesi."""
    # Ajanları oluştur
    researcher = Agent(
        role='Araştırmacı',
        goal='Verilen konu hakkında kapsamlı araştırma yap',
        backstory='Detaylara karşı keskin bir gözünüz olan uzman bir araştırmacısınız',
        verbose=True,
        allow_delegation=False,
        llm=gpt4_model
    )

    writer = Agent(
        role='Yazar',
        goal='Araştırmaya dayalı, uygun markdown biçimlendirmesi kullanan detaylı ve ilgi çekici bir makale yaz',
        backstory='Bilgilendirici içerik oluşturma ve markdown ile güzel biçimlendirme konusunda uzman, yetenekli bir yazarsınız',
        verbose=True,
        allow_delegation=False,
        llm=gpt4_model
    )

    editor = Agent(
        role='Editör',
        goal='Makaleyi netlik, doğruluk, ilgi çekicilik ve uygun markdown biçimlendirmesi açısından gözden geçir ve iyileştir',
        backstory='Kaliteli içerik ve mükemmel markdown yapısı için keskin bir göze sahip deneyimli bir editörsünüz',
        verbose=True,
        allow_delegation=False,
        llm=gpt4_model
    )

    # Görevleri oluştur
    research_task = Task(
        description=f"Konu hakkında kapsamlı araştırma yap: {topic}. Anahtar bilgileri, istatistikleri ve uzman görüşlerini topla.",
        agent=researcher,
        expected_output="Verilen konu hakkında anahtar bilgileri, istatistikleri ve uzman görüşlerini içeren kapsamlı bir araştırma raporu."
    )

    writing_task = Task(
        description="""Sağlanan araştırmayı kullanarak detaylı ve ilgi çekici bir makale yaz. 
        Uygun yapı, akış ve netlik sağlayın. Makaleyi markdown kullanarak biçimlendirin, şunları içerecek şekilde:
        1. Ana başlık (H1)
        2. Bölüm başlıkları (H2)
        3. Uygun yerlerde alt bölüm başlıkları (H3)
        4. İlgili yerlerde madde işaretleri veya numaralı listeler
        5. Anahtar noktaları kalın veya italik metin kullanarak vurgulama
        İçeriğin iyi organize edildiğinden ve okunması kolay olduğundan emin olun.""",
        agent=writer,
        expected_output="Sağlanan araştırmaya dayalı, uygun başlıklar ve alt başlıklarla markdown formatında biçimlendirilmiş, iyi yapılandırılmış, detaylı ve ilgi çekici bir makale."
    )

    editing_task = Task(
        description="""Makaleyi netlik, doğruluk, ilgi çekicilik ve uygun markdown biçimlendirmesi açısından gözden geçirin. 
        Şunlardan emin olun:
        1. Markdown biçimlendirmesi doğru ve tutarlı
        2. Başlıklar ve alt başlıklar uygun şekilde kullanılmış
        3. İçerik akışı mantıklı ve ilgi çekici
        4. Anahtar noktalar doğru şekilde vurgulanmış
        Hem içerik hem de biçimlendirme açısından gerekli düzenlemeleri ve iyileştirmeleri yapın.""",
        agent=editor,
        expected_output="Netlik, doğruluk, ilgi çekicilik ve uygun markdown biçimlendirmesi açısından iyileştirilmiş, son, düzeltilmiş makale versiyonu."
    )

    # Ekibi oluştur
    crew = Crew(
        agents=[researcher, writer, editor],
        tasks=[research_task, writing_task, editing_task],
        verbose=2,
        process=Process.sequential
    )

    return crew

# Streamlit uygulaması
st.set_page_config(page_title="Çoklu Ajan AI Araştırmacı", page_icon="📝")

# Daha iyi görünüm için özel CSS
st.markdown("""
    <style>
    .stApp {
        max-width: 1800px;
        margin: 0 auto;
        font-family: Arial, sans-serif;
    }
    .st-bw {
        background-color: #f0f2f6;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
    }
    .stTextInput>div>div>input {
        background-color: #ffffff;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📝 Çoklu Ajan AI Araştırmacı")

# API anahtarı girişi için kenar çubuğu
with st.sidebar:
    st.header("Yapılandırma")
    api_key = st.text_input("OpenAI API Anahtarınızı girin:", type="password")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
        gpt4_model = ChatOpenAI(model_name="gpt-4o-mini")
        st.success("API Anahtarı başarıyla ayarlandı!")
    else:
        st.info("Devam etmek için lütfen OpenAI API Anahtarınızı girin.")

# Ana içerik
st.markdown("AI ajanları kullanarak herhangi bir konuda detaylı makaleler oluşturun!")

topic = st.text_input("Makale için konuyu girin:", placeholder="örn., Yapay Zekanın Sağlık Hizmetlerine Etkisi")

if st.button("Makale Oluştur"):
    if not api_key:
        st.error("Lütfen kenar çubuğuna OpenAI API Anahtarınızı girin.")
    elif not topic:
        st.warning("Lütfen makale için bir konu girin.")
    else:
        with st.spinner("🤖 AI ajanları makaleniz üzerinde çalışıyor..."):
            crew = create_article_crew(topic)
            result = crew.kickoff()
            st.markdown(result)

st.markdown("---")
st.markdown("CrewAI ve OpenAI tarafından desteklenmektedir :heart:")