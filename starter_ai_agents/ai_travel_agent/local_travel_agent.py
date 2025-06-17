from textwrap import dedent
from agno.agent import Agent
from agno.tools.serpapi import SerpApiTools
import streamlit as st
from agno.models.ollama import Ollama

# Streamlit uygulamasını ayarla
st.title("Llama-3.2 Kullanan AI Seyahat Planlayıcı ✈️")
st.caption("Yerel Llama-3 kullanarak otomatik olarak kişiselleştirilmiş bir seyahat planı oluşturun")

# Kullanıcıdan SerpAPI anahtarını al
serp_api_key = st.text_input("Arama işlevselliği için Serp API Anahtarını girin", type="password")

if serp_api_key:
    researcher = Agent(
        name="Araştırmacı",
        role="Kullanıcı tercihlerine göre seyahat destinasyonları, aktiviteler ve konaklama yerleri arar",
        model=Ollama(id="llama3.2", max_tokens=1024),
        description=dedent(
            """\
        Sen birinci sınıf bir seyahat araştırmacısısın. Kullanıcının seyahat destinasyonu ve kaç gün seyahat etmek istediği verildiğinde,
        ilgili seyahat aktiviteleri ve konaklama yerleri için arama terimleri oluştur.
        Ardından her terim için web'de arama yap, sonuçları analiz et ve kullanıcıya en alakalı 10 sonucu döndür.
        """
        ),
        instructions=[
            "Kullanıcının seyahat destinasyonu ve kaç gün seyahat etmek istediği verildiğinde, önce o destinasyon ve gün sayısıyla ilgili 3 arama terimi oluştur.",
            "Her arama terimi için `search_google` kullan ve sonuçları analiz et."
            "Tüm aramaların sonuçlarından, kullanıcının tercihlerine en uygun 10 sonucu döndür.",
            "Unutma: sonuçların kalitesi önemlidir.",
        ],
        tools=[SerpApiTools(api_key=serp_api_key)],
        add_datetime_to_instructions=True,
    )
    planner = Agent(
        name="Planlayıcı",
        role="Kullanıcı tercihleri ve araştırma sonuçlarına göre bir taslak seyahat planı oluşturur",
        model=Ollama(id="llama3.2", max_tokens=1024),
        description=dedent(
            """\
        Sen kıdemli bir seyahat planlayıcısısın. Kullanıcının seyahat destinasyonu, kaç gün seyahat etmek istediği ve bir araştırma sonuçları listesi verildiğinde,
        amacın kullanıcının ihtiyaçlarını ve tercihlerini karşılayan bir taslak seyahat planı oluşturmaktır.
        """
        ),
        instructions=[
            "Kullanıcının seyahat destinasyonu, kaç gün seyahat etmek istediği ve bir araştırma sonuçları listesi verildiğinde, önerilen aktiviteleri ve konaklama yerlerini içeren bir taslak seyahat planı oluştur.",
            "Seyahat planının iyi yapılandırılmış, bilgilendirici ve ilgi çekici olduğundan emin ol.",
            "Mümkün olduğunca gerçekleri alıntılayarak, nüanslı ve dengeli bir seyahat planı sağladığından emin ol.",
            "Unutma: seyahat planının kalitesi önemlidir.",
            "Netlik, tutarlılık ve genel kaliteye odaklan.",
            "Asla gerçekleri uydurma veya intihal yapma. Her zaman uygun atıf sağla.",
        ],
        add_datetime_to_instructions=True,
    )

    # Kullanıcının destinasyonu ve kaç gün seyahat etmek istediği için giriş alanları
    destination = st.text_input("Nereye gitmek istiyorsunuz?")
    num_days = st.number_input("Kaç gün seyahat etmek istiyorsunuz?", min_value=1, max_value=30, value=7)

    if st.button("Seyahat Planı Oluştur"):
        with st.spinner("İşleniyor..."):
            # Asistanın yanıtını al
            response = planner.run(f"{destination} için {num_days} gün", stream=False)
            st.write(response.content)