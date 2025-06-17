# Gerekli kütüphaneleri içe aktar
from textwrap import dedent
from agno.agent import Agent
from agno.tools.serpapi import SerpApiTools
from agno.tools.newspaper4k import Newspaper4kTools
import streamlit as st
from agno.models.openai import OpenAIChat

# Streamlit uygulamasını ayarla
st.title("AI Gazeteci Ajanı 🗞️")
st.caption("GPT-4o kullanarak araştırma, yazma ve düzenleme ile yüksek kaliteli makaleler oluşturun")

# Kullanıcıdan OpenAI API anahtarını al
openai_api_key = st.text_input("GPT-4o'ya erişmek için OpenAI API Anahtarını girin", type="password")

# Kullanıcıdan SerpAPI anahtarını al
serp_api_key = st.text_input("Arama işlevselliği için Serp API Anahtarını girin", type="password")

if openai_api_key and serp_api_key:
    searcher = Agent(
        name="Araştırmacı",
        role="Bir konuya göre en iyi URL'leri arar",
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        description=dedent(
            """\
        Siz New York Times için dünya çapında bir gazetecisiniz. Bir konu verildiğinde, o konu hakkında bir makale yazmak için 3 arama terimi oluşturun.
        Ardından her terim için web'de arama yapın, sonuçları analiz edin ve en alakalı 10 URL'yi döndürün.
        """
        ),
        instructions=[
            "Bir konu verildiğinde, önce o konuyla ilgili 3 arama terimi oluşturun.",
            "Her arama terimi için `search_google` kullanın ve sonuçları analiz edin."
            "Tüm aramaların sonuçlarından, konuyla en alakalı 10 URL'yi döndürün.",
            "Unutmayın: New York Times için yazıyorsunuz, bu yüzden kaynakların kalitesi önemlidir.",
        ],
        tools=[SerpApiTools(api_key=serp_api_key)],
        add_datetime_to_instructions=True,
    )
    writer = Agent(
        name="Yazar",
        role="URL'lerden metin alır ve yüksek kaliteli bir makale yazar",
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        description=dedent(
            """\
        Siz New York Times için kıdemli bir yazarsınız. Bir konu ve URL listesi verildiğinde,
        amacınız konu hakkında yüksek kaliteli, NYT'ye layık bir makale yazmaktır.
        """
        ),
        instructions=[
            "Bir konu ve URL listesi verildiğinde, önce `get_article_text` kullanarak makaleyi okuyun."
            "Ardından konu hakkında yüksek kaliteli, NYT'ye layık bir makale yazın."
            "Makale iyi yapılandırılmış, bilgilendirici ve ilgi çekici olmalıdır",
            "Uzunluğun en az bir NYT kapak hikayesi kadar olmasını sağlayın -- en az 15 paragraf.",
            "Mümkün olduğunca gerçekleri alıntılayarak dengeli ve nüanslı bir görüş sunun.",
            "Unutmayın: New York Times için yazıyorsunuz, bu yüzden makalenin kalitesi önemlidir.",
            "Netlik, tutarlılık ve genel kaliteye odaklanın.",
            "Asla gerçek uydurmayın veya intihal yapmayın. Her zaman uygun atıf sağlayın.",
        ],
        tools=[Newspaper4kTools()],
        add_datetime_to_instructions=True,
        markdown=True,
    )

    editor = Agent(
        name="Editör",
        model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
        team=[searcher, writer],
        description="Siz kıdemli bir NYT editörüsünüz. Bir konu verildiğinde, amacınız NYT'ye layık bir makale yazmaktır.",
        instructions=[
            "Bir konu verildiğinde, araştırma gazetecisinden o konu için en alakalı URL'leri aramasını isteyin.",
            "Ardından konunun açıklamasını ve URL'leri yazara ileterek makalenin taslağını alın.",
            "Makaleyi New York Times'ın yüksek standartlarını karşıladığından emin olmak için düzenleyin, gözden geçirin ve iyileştirin.",
            "Makale son derece açık ve iyi yazılmış olmalıdır. "
            "Netlik, tutarlılık ve genel kaliteye odaklanın.",
            "Makalenin ilgi çekici ve bilgilendirici olduğundan emin olun.",
            "Unutmayın: Makale yayınlanmadan önce son kapı bekçisisiniz.",
        ],
        add_datetime_to_instructions=True,
        markdown=True,
    )

    # Rapor sorgusu için giriş alanı
    query = st.text_input("AI gazetecinin hangi konuda bir makale yazmasını istiyorsunuz?")

    if query:
        with st.spinner("İşleniyor..."):
            # Asistanın yanıtını al
            response = editor.run(query, stream=False)
            st.write(response.content)