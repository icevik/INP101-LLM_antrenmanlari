from textwrap import dedent
from agno.agent import Agent
from agno.tools.serpapi import SerpApiTools
import streamlit as st
from agno.models.openai import OpenAIChat

# Streamlit uygulamasını ayarla
st.title("AI Kişisel Finans Planlayıcı 💰")
st.caption("GPT-4o kullanarak kişiselleştirilmiş bütçeler, yatırım planları ve tasarruf stratejileri oluşturarak finanslarınızı yönetin")

# Kullanıcıdan OpenAI API anahtarını al
openai_api_key = st.text_input("GPT-4o'ya erişmek için OpenAI API Anahtarını girin", type="password")

# Kullanıcıdan SerpAPI anahtarını al
serp_api_key = st.text_input("Arama işlevselliği için Serp API Anahtarını girin", type="password")

if openai_api_key and serp_api_key:
    researcher = Agent(
        name="Araştırmacı",
        role="Kullanıcı tercihlerine göre finansal tavsiyeler, yatırım fırsatları ve tasarruf stratejileri arar",
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        description=dedent(
            """\
        Siz dünya standartlarında bir finansal araştırmacısınız. Kullanıcının finansal hedefleri ve mevcut finansal durumu göz önüne alındığında,
        ilgili finansal tavsiyeler, yatırım fırsatları ve tasarruf stratejileri bulmak için arama terimleri listesi oluşturun.
        Ardından her terim için web'de arama yapın, sonuçları analiz edin ve en alakalı 10 sonucu döndürün.
        """
        ),
        instructions=[
            "Kullanıcının finansal hedefleri ve mevcut finansal durumu göz önüne alındığında, önce bu hedeflerle ilgili 3 arama terimi oluşturun.",
            "Her arama terimi için `search_google` kullanın ve sonuçları analiz edin.",
            "Tüm aramaların sonuçlarından, kullanıcının tercihlerine en uygun 10 sonucu döndürün.",
            "Unutmayın: sonuçların kalitesi önemlidir.",
        ],
        tools=[SerpApiTools(api_key=serp_api_key)],
        add_datetime_to_instructions=True,
    )
    planner = Agent(
        name="Planlayıcı",
        role="Kullanıcı tercihleri ve araştırma sonuçlarına göre kişiselleştirilmiş finansal plan oluşturur",
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        description=dedent(
            """\
        Siz kıdemli bir finansal planlayıcısınız. Kullanıcının finansal hedefleri, mevcut finansal durumu ve araştırma sonuçları listesi göz önüne alındığında,
        amacınız kullanıcının ihtiyaçlarını ve tercihlerini karşılayan kişiselleştirilmiş bir finansal plan oluşturmaktır.
        """
        ),
        instructions=[
            "Kullanıcının finansal hedefleri, mevcut finansal durumu ve araştırma sonuçları listesi göz önüne alındığında, önerilen bütçeler, yatırım planları ve tasarruf stratejileri içeren kişiselleştirilmiş bir finansal plan oluşturun.",
            "Planın iyi yapılandırılmış, bilgilendirici ve ilgi çekici olmasını sağlayın.",
            "Mümkün olduğunca gerçekleri alıntılayarak dengeli ve detaylı bir plan sunun.",
            "Unutmayın: planın kalitesi önemlidir.",
            "Netlik, tutarlılık ve genel kaliteye odaklanın.",
            "Asla gerçekleri uydurmayın veya intihal yapmayın. Her zaman uygun atıfları sağlayın.",
        ],
        add_datetime_to_instructions=True,
    )

    # Kullanıcının finansal hedefleri ve mevcut finansal durumu için giriş alanları
    financial_goals = st.text_input("Finansal hedefleriniz nelerdir?")
    current_situation = st.text_area("Mevcut finansal durumunuzu açıklayın")

    if st.button("Finansal Plan Oluştur"):
        with st.spinner("İşleniyor..."):
            # Asistanın yanıtını al
            response = planner.run(f"Finansal hedefler: {financial_goals}, Mevcut durum: {current_situation}", stream=False)
            st.write(response.content)
