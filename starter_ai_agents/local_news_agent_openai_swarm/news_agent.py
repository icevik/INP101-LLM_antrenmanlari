import streamlit as st
from duckduckgo_search import DDGS
from swarm import Swarm, Agent
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
MODEL = "llama3.2:latest"
client = Swarm()

st.set_page_config(page_title="Yapay Zeka Haber İşleyici", page_icon="📰")
st.title("📰 Haber Özeti Ajanı")

def search_news(topic):
    """DuckDuckGo kullanarak haber makalelerini ara"""
    with DDGS() as ddg:
        results = ddg.text(f"{topic} haber {datetime.now().strftime('%Y-%m')}", max_results=3)
        if results:
            news_results = "\n\n".join([
                f"Başlık: {result['title']}\nURL: {result['href']}\nÖzet: {result['body']}" 
                for result in results
            ])
            return news_results
        return f"{topic} için haber bulunamadı."

# Özelleştirilmiş ajanları oluştur
search_agent = Agent(
    name="Haber Arama Uzmanı",
    instructions="""
    Sen bir haber arama uzmanısın. Görevin:
    1. Verilen konu hakkında en ilgili ve güncel haberleri ara
    2. Sonuçların güvenilir kaynaklardan olduğundan emin ol
    3. Ham arama sonuçlarını yapılandırılmış bir formatta döndür
    """,
    functions=[search_news],
    model=MODEL
)

synthesis_agent = Agent(
    name="Haber Sentezleyici",
    instructions="""
    Sen bir haber sentezleme uzmanısın. Görevin:
    1. Sağlanan ham haber makalelerini analiz et
    2. Ana temaları ve önemli bilgileri belirle
    3. Birden fazla kaynaktan bilgileri birleştir
    4. Kapsamlı ama özlü bir sentez oluştur
    5. Gerçeklere odaklan ve gazetecilik nesnelliğini koru
    6. Açık, profesyonel bir tarzda yaz
    Ana noktaların 2-3 paragraf sentezini sağla.
    """,
    model=MODEL
)

summary_agent = Agent(
    name="Haber Özetleyici",
    instructions="""
    Sen AP ve Reuters tarzı netliği dijital çağ kısalığıyla birleştiren uzman bir haber özetleyicisisin.

    Görevin:
    1. Temel Bilgiler:
       - En haber değeri taşıyan gelişmeyle başla
       - Ana paydaşları ve eylemlerini dahil et
       - İlgiliyse kritik sayıları/verileri ekle
       - Neden şimdi önemli olduğunu açıkla
       - Acil etkileri belirt

    2. Stil Kuralları:
       - Güçlü, aktif fiiller kullan
       - Genel değil, spesifik ol
       - Gazetecilik nesnelliğini koru
       - Her kelimeyi say
       - Gerekirse teknik terimleri açıkla

    Format: Bilgilendiren ve ilgi çeken 250-400 kelimelik tek bir paragraf oluştur.
    Kalıp: [Ana Haber] + [Ana Detaylar/Veriler] + [Neden Önemli/Sonraki Adımlar]

    Odaklan: Ne oldu? Neden önemli? Etkisi ne?

    ÖNEMLİ: SADECE özet paragrafını sağla. "İşte bir özet" veya "AP/Reuters tarzında" gibi 
    giriş ifadeleri, etiketler veya meta-metin ekleme.
    Doğrudan haber içeriğiyle başla.
    """,
    model=MODEL
)

def process_news(topic):
    """Haber işleme iş akışını çalıştır"""
    with st.status("Haberler işleniyor...", expanded=True) as status:
        # Arama
        status.write("🔍 Haberler aranıyor...")
        search_response = client.run(
            agent=search_agent,
            messages=[{"role": "user", "content": f"{topic} hakkında güncel haberleri bul"}]
        )
        raw_news = search_response.messages[-1]["content"]
        
        # Sentezleme
        status.write("🔄 Bilgiler sentezleniyor...")
        synthesis_response = client.run(
            agent=synthesis_agent,
            messages=[{"role": "user", "content": f"Bu haber makalelerini sentezle:\n{raw_news}"}]
        )
        synthesized_news = synthesis_response.messages[-1]["content"]
        
        # Özetleme
        status.write("📝 Özet oluşturuluyor...")
        summary_response = client.run(
            agent=summary_agent,
            messages=[{"role": "user", "content": f"Bu sentezi özetle:\n{synthesized_news}"}]
        )
        return raw_news, synthesized_news, summary_response.messages[-1]["content"]

# Kullanıcı Arayüzü
topic = st.text_input("Haber konusunu girin:", value="yapay zeka")
if st.button("Haberleri İşle", type="primary"):
    if topic:
        try:
            raw_news, synthesized_news, final_summary = process_news(topic)
            st.header(f"📝 Haber Özeti: {topic}")
            st.markdown(final_summary)
        except Exception as e:
            st.error(f"Bir hata oluştu: {str(e)}")
    else:
        st.error("Lütfen bir konu girin!")