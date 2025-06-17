import streamlit as st
from agno.agent import Agent
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.models.anthropic import Claude
from agno.tools.newspaper4k import Newspaper4kTools
from agno.tools import Tool
import logging

logging.basicConfig(level=logging.DEBUG)

# Streamlit uygulamasını ayarlama
st.title("AI Startup Trend Analiz Ajanı 📈")
st.caption("İlgi alanınıza göre en son trend analizi ve startup fırsatlarını tek tıkla alın!")

topic = st.text_input("Startup'ınız için ilgi alanını girin:")
anthropic_api_key = st.sidebar.text_input("Anthropic API Anahtarını Girin", type="password")

if st.button("Analiz Oluştur"):
    if not anthropic_api_key:
        st.warning("Lütfen gerekli API anahtarını girin.")
    else:
        with st.spinner("İsteğiniz işleniyor..."):
            try:
                # Anthropic modelini başlatma
                anthropic_model = Claude(id ="claude-3-5-sonnet-20240620",api_key=anthropic_api_key)

                # Haber Toplayıcı Ajanı Tanımlama - Duckduckgo_search aracı, bir Ajanın web'de bilgi aramasını sağlar.
                search_tool = DuckDuckGoTools(search=True, news=True, fixed_max_results=5)
                news_collector = Agent(
                    name="Haber Toplayıcı",
                    role="Verilen konu hakkında son haber makalelerini toplar",
                    tools=[search_tool],
                    model=anthropic_model,
                    instructions=["Konu hakkında en son makaleleri topla"],
                    show_tool_calls=True,
                    markdown=True,
                )

                # Özet Yazıcı Ajanı Tanımlama
                news_tool = Newspaper4kTools(read_article=True, include_summary=True)
                summary_writer = Agent(
                    name="Özet Yazıcı",
                    role="Toplanan haber makalelerini özetler",
                    tools=[news_tool],
                    model=anthropic_model,
                    instructions=["Makalelerin kısa özetlerini sağla"],
                    show_tool_calls=True,
                    markdown=True,
                )

                # Trend Analiz Ajanı Tanımlama
                trend_analyzer = Agent(
                    name="Trend Analizci",
                    role="Özetlerden trendleri analiz eder",
                    model=anthropic_model,
                    instructions=["Yükselen trendleri ve startup fırsatlarını belirle"],
                    show_tool_calls=True,
                    markdown=True,
                )

                # phidata'nın çoklu ajan takımı kurulumu:
                agent_team = Agent(
                    agents=[news_collector, summary_writer, trend_analyzer],
                    instructions=[
                        "Öncelikle, kullanıcının belirttiği konuyla ilgili son haber makalelerini aramak için DuckDuckGo'yu kullanın.",
                        "Ardından, toplanan makale bağlantılarını özet yazıcıya sağlayın.",
                        "Önemli: Özet yazıcının okuması için tüm makale bağlantılarının alındığından emin olmalısınız.",
                        "Sonra, özet yazıcı makaleleri okuyacak ve her birinin kısa özetlerini hazırlayacak.",
                        "Özetleme sonrasında, özetler trend analizciye iletilecek.",
                        "Son olarak, trend analizci, sağlanan özetlere dayanarak yükselen trendleri ve potansiyel startup fırsatlarını, herhangi bir genç girişimcinin kolayca okuyabileceği detaylı bir Rapor formunda belirleyecek."
                    ],
                    show_tool_calls=True,
                    markdown=True,
                )

                # İş akışını yürütme
                # Adım 1: Haberleri topla
                news_response = news_collector.run(f"{topic} hakkında son haberleri topla")
                articles = news_response.content

                # Adım 2: Makaleleri özetle
                summary_response = summary_writer.run(f"Aşağıdaki makaleleri özetle:\n{articles}")
                summaries = summary_response.content

                # Adım 3: Trendleri analiz et
                trend_response = trend_analyzer.run(f"Aşağıdaki özetlerden trendleri analiz et:\n{summaries}")
                analysis = trend_response.content

                # Sonuçları görüntüle - eğer bunu daha fazla kullanmak isterseniz, özetleri almak için aşağıdaki 2 satırı yorum satırından çıkarabilirsiniz!
                # st.subheader("Haber Özetleri")
                # # st.write(summaries)

                st.subheader("Trend Analizi ve Potansiyel Startup Fırsatları")
                st.write(analysis)

            except Exception as e:
                st.error(f"Bir hata oluştu: {e}")
else:
    st.info("Başlamak için konuyu ve API anahtarlarını girin, ardından 'Analiz Oluştur' düğmesine tıklayın.")
