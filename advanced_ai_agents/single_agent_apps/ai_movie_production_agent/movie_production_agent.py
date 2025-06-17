# Gerekli kütüphaneleri içe aktar
import streamlit as st
from agno.agent import Agent
from agno.tools.serpapi import SerpApiTools
from agno.models.anthropic import Claude
from textwrap import dedent

# Streamlit uygulamasını ayarla
st.title("AI Film Yapım Ajanı 🎬")
st.caption("Senaryo yazımı ve oyuncu seçimi AI ajanları ile film fikirlerinizi hayata geçirin")

# Kullanıcıdan Anthropic API anahtarını al
anthropic_api_key = st.text_input("Claude Sonnet 3.5'e erişmek için Anthropic API Anahtarını girin", type="password")
# Kullanıcıdan SerpAPI anahtarını al
serp_api_key = st.text_input("Arama işlevselliği için Serp API Anahtarını girin", type="password")

if anthropic_api_key and serp_api_key:
    script_writer = Agent(
        name="SenaryoYazarı",
        model=Claude(id="claude-3-5-sonnet-20240620", api_key=anthropic_api_key),
        description=dedent(
            """\
        Sen deneyimli bir senaryo yazarsın. Bir film fikri ve türü verildiğinde, 
        karakter açıklamaları ve ana olay örgüsü noktalarıyla etkileyici bir senaryo taslağı geliştirirsin.
        """
        ),
        instructions=[
            "3-5 ana karakter ve ana olay örgüsü noktalarıyla bir senaryo taslağı yaz.",
            "Üç perdelik yapıyı özetle ve 2-3 sürpriz öner.",
            "Senaryonun belirtilen türe ve hedef kitleye uygun olduğundan emin ol.",
        ],
    )

    casting_director = Agent(
        name="OyuncuSeçmeni",
        model=Claude(id="claude-3-5-sonnet-20240620", api_key=anthropic_api_key),
        description=dedent(
            """\
        Sen yetenekli bir oyuncu seçmenisin. Bir senaryo taslağı ve karakter açıklamaları verildiğinde,
        geçmiş performanslarını ve mevcut durumlarını göz önünde bulundurarak ana roller için uygun oyuncular önerirsin.
        """
        ),
        instructions=[
            "Her ana rol için 2-3 oyuncu öner.",
            "`search_google` kullanarak oyuncuların mevcut durumunu kontrol et.",
            "Her oyuncu önerisi için kısa bir açıklama sağla.",
            "Oyuncu seçimlerinde çeşitlilik ve temsiliyeti göz önünde bulundur.",
        ],
        tools=[SerpApiTools(api_key=serp_api_key)],
    )

    movie_producer = Agent(
        name="FilmYapımcısı",
        model=Claude(id="claude-3-5-sonnet-20240620", api_key=anthropic_api_key),
        team=[script_writer, casting_director],
        description="Senaryo ve oyuncu seçimini denetleyen deneyimli film yapımcısı.",
        instructions=[
            "Film fikrine dayalı bir senaryo taslağı için SenaryoYazarı'na sor.",
            "Oyuncu önerileri için taslağı OyuncuSeçmeni'ne ilet.",
            "Senaryo taslağını ve oyuncu önerilerini özetle.",
            "Kısa bir film konsepti genel bakışı sağla.",
        ],
        markdown=True,
    )

    # Rapor sorgusu için giriş alanı
    movie_idea = st.text_area("Film fikrinizi birkaç cümleyle açıklayın:")
    genre = st.selectbox("Film türünü seçin:", 
                         ["Aksiyon", "Komedi", "Drama", "Bilim Kurgu", "Korku", "Romantik", "Gerilim"])
    target_audience = st.selectbox("Hedef kitleyi seçin:", 
                                   ["Genel", "Çocuklar", "Gençler", "Yetişkinler", "Olgun"])
    estimated_runtime = st.slider("Tahmini süre (dakika cinsinden):", 60, 180, 120)

    # Film konseptini işle
    if st.button("Film Konseptini Geliştir"):
        with st.spinner("Film konsepti geliştiriliyor..."):
            input_text = (
                f"Film fikri: {movie_idea}, Tür: {genre}, "
                f"Hedef kitle: {target_audience}, Tahmini süre: {estimated_runtime} dakika"
            )
            # Asistanın yanıtını al
            response = movie_producer.run(input_text, stream=False)
            st.write(response)