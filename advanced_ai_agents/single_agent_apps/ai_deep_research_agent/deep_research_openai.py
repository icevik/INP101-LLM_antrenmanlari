import asyncio
import streamlit as st
from typing import Dict, Any, List
from agents import Agent, Runner, trace
from agents import set_default_openai_key
from firecrawl import FirecrawlApp
from agents.tool import function_tool

# Sayfa yapılandırması
st.set_page_config(
    page_title="OpenAI Derin Araştırma Ajanı",
    page_icon="📘",
    layout="wide"
)

# API anahtarları için oturum durumunu başlat
if "openai_api_key" not in st.session_state:
    st.session_state.openai_api_key = ""
if "firecrawl_api_key" not in st.session_state:
    st.session_state.firecrawl_api_key = ""

# API anahtarları için kenar çubuğu
with st.sidebar:
    st.title("API Yapılandırması")
    openai_api_key = st.text_input(
        "OpenAI API Anahtarı", 
        value=st.session_state.openai_api_key,
        type="password"
    )
    firecrawl_api_key = st.text_input(
        "Firecrawl API Anahtarı", 
        value=st.session_state.firecrawl_api_key,
        type="password"
    )
    
    if openai_api_key:
        st.session_state.openai_api_key = openai_api_key
        set_default_openai_key(openai_api_key)
    if firecrawl_api_key:
        st.session_state.firecrawl_api_key = firecrawl_api_key

# Ana içerik
st.title("📘 OpenAI Derin Araştırma Ajanı")
st.markdown("Bu OpenAI Ajanı, OpenAI Agents SDK'dan Firecrawl kullanarak herhangi bir konuda derin araştırma yapar")

# Araştırma konusu girişi
research_topic = st.text_input("Araştırma konunuzu girin:", placeholder="örn., Yapay Zeka'daki son gelişmeler")

# Orijinal deep_research aracını koru
@function_tool
async def deep_research(query: str, max_depth: int, time_limit: int, max_urls: int) -> Dict[str, Any]:
    """
    Firecrawl'ın derin araştırma endpoint'ini kullanarak kapsamlı web araştırması yapın.
    """
    try:
        # FirecrawlApp'i oturum durumundaki API anahtarıyla başlat
        firecrawl_app = FirecrawlApp(api_key=st.session_state.firecrawl_api_key)
        
        # Araştırma parametrelerini tanımla
        params = {
            "maxDepth": max_depth,
            "timeLimit": time_limit,
            "maxUrls": max_urls
        }
        
        # Gerçek zamanlı güncellemeler için bir geri çağırma ayarla
        def on_activity(activity):
            st.write(f"[{activity['type']}] {activity['message']}")
        
        # Derin araştırmayı çalıştır
        with st.spinner("Derin araştırma yapılıyor..."):
            results = firecrawl_app.deep_research(
                query=query,
                params=params,
                on_activity=on_activity
            )
        
        return {
            "success": True,
            "final_analysis": results['data']['finalAnalysis'],
            "sources_count": len(results['data']['sources']),
            "sources": results['data']['sources']
        }
    except Exception as e:
        st.error(f"Derin araştırma hatası: {str(e)}")
        return {"error": str(e), "success": False}

# Orijinal ajanları koru
research_agent = Agent(
    name="research_agent",
    instructions="""Herhangi bir konuda derin web araştırması yapabilen bir araştırma asistanısınız.

    Bir araştırma konusu veya soru verildiğinde:
    1. Kapsamlı bilgi toplamak için deep_research aracını kullanın
       - Her zaman bu parametreleri kullanın:
         * max_depth: 3 (orta derinlik için)
         * time_limit: 180 (3 dakika)
         * max_urls: 10 (yeterli kaynak)
    2. Araç web'de arama yapacak, birden fazla kaynağı analiz edecek ve bir sentez sağlayacak
    3. Araştırma sonuçlarını gözden geçirin ve iyi yapılandırılmış bir rapora dönüştürün
    4. Tüm kaynaklar için uygun alıntılar ekleyin
    5. Önemli bulguları ve içgörüleri vurgulayın
    """,
    tools=[deep_research]
)

elaboration_agent = Agent(
    name="elaboration_agent",
    instructions="""Araştırma detaylandırmasında uzmanlaşmış bir içerik geliştiricisisiniz.

    Bir araştırma raporu verildiğinde:
    1. Raporun yapısını ve içeriğini analiz edin
    2. Raporu şu şekilde geliştirin:
       - Karmaşık kavramların daha detaylı açıklamalarını ekleyin
       - İlgili örnekler, vaka çalışmaları ve gerçek dünya uygulamalarını dahil edin
       - Ana noktaları ek bağlam ve nüanslarla genişletin
       - Görsel öğeler açıklamaları ekleyin (grafikler, diyagramlar, infografikler)
       - En son trendleri ve gelecek tahminlerini dahil edin
       - Farklı paydaşlar için pratik etkileri önerin
    3. Akademik titizliği ve gerçek doğruluğu koruyun
    4. Orijinal yapıyı korurken daha kapsamlı hale getirin
    5. Tüm eklemelerin konuyla ilgili ve değerli olduğundan emin olun
    """
)

async def run_research_process(topic: str):
    """Tam araştırma sürecini çalıştır."""
    # Adım 1: İlk Araştırma
    with st.spinner("İlk araştırma yapılıyor..."):
        research_result = await Runner.run(research_agent, topic)
        initial_report = research_result.final_output
    
    # İlk raporu bir genişletilebilir bölümde göster
    with st.expander("İlk Araştırma Raporunu Görüntüle"):
        st.markdown(initial_report)
    
    # Adım 2: Raporu geliştir
    with st.spinner("Rapor ek bilgilerle geliştiriliyor..."):
        elaboration_input = f"""
        ARAŞTIRMA KONUSU: {topic}
        
        İLK ARAŞTIRMA RAPORU:
        {initial_report}
        
        Lütfen bu araştırma raporunu akademik titizliği ve gerçek doğruluğu koruyarak ek bilgiler, örnekler, vaka çalışmaları 
        ve daha derin içgörülerle geliştirin.
        """
        
        elaboration_result = await Runner.run(elaboration_agent, elaboration_input)
        enhanced_report = elaboration_result.final_output
    
    return enhanced_report

# Ana araştırma süreci
if st.button("Araştırmayı Başlat", disabled=not (openai_api_key and firecrawl_api_key and research_topic)):
    if not openai_api_key or not firecrawl_api_key:
        st.warning("Lütfen kenar çubuğuna her iki API anahtarını da girin.")
    elif not research_topic:
        st.warning("Lütfen bir araştırma konusu girin.")
    else:
        try:
            # Son rapor için yer tutucu oluştur
            report_placeholder = st.empty()
            
            # Araştırma sürecini çalıştır
            enhanced_report = asyncio.run(run_research_process(research_topic))
            
            # Geliştirilmiş raporu göster
            report_placeholder.markdown("## Geliştirilmiş Araştırma Raporu")
            report_placeholder.markdown(enhanced_report)
            
            # İndirme düğmesi ekle
            st.download_button(
                "Raporu İndir",
                enhanced_report,
                file_name=f"{research_topic.replace(' ', '_')}_rapor.md",
                mime="text/markdown"
            )
            
        except Exception as e:
            st.error(f"Bir hata oluştu: {str(e)}")

# Alt bilgi
st.markdown("---")
st.markdown("OpenAI Agents SDK ve Firecrawl tarafından desteklenmektedir") 