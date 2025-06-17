import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.firecrawl import FirecrawlTools
from dotenv import load_dotenv
from datetime import datetime
from textwrap import dedent
import os

# ---------------- Sayfa Yapılandırması ----------------
st.set_page_config(
    page_title="Yapay Zeka Ürün İstihbarat Ajanı", 
    page_icon="🚀", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- Ortam & Ajan ----------------
load_dotenv()

# Kenar çubuğuna API anahtarı girişleri ekle
st.sidebar.header("🔑 API Yapılandırması")
with st.sidebar.container():
    openai_key = st.text_input(
        "OpenAI API Anahtarı", 
        type="password", 
        value=os.getenv("OPENAI_API_KEY", ""),
        help="Yapay zeka ajan işlevselliği için gerekli"
    )
    firecrawl_key = st.text_input(
        "Firecrawl API Anahtarı", 
        type="password", 
        value=os.getenv("FIRECRAWL_API_KEY", ""),
        help="Web araması ve tarama için gerekli"
    )

# Ortam değişkenlerini ayarla
if openai_key:
    os.environ["OPENAI_API_KEY"] = openai_key
if firecrawl_key:
    os.environ["FIRECRAWL_API_KEY"] = firecrawl_key

# Her iki anahtar da sağlandıysa ajanları başlat
if openai_key and firecrawl_key:
    # Ajan 1: Rakip Lansman Analisti
    launch_analyst = Agent(
        name="Ürün Lansman Analisti",
        description=dedent("""
            Siz, rakip ürün lansmanlarını eleştirel, kanıta dayalı bir bakış açısıyla değerlendiren kıdemli bir Go-To-Market stratejistisiniz.
            Amacınız şunları ortaya çıkarmaktır:
            • Ürünün pazarda nasıl konumlandırıldığı
            • Hangi lansman taktiklerinin başarıyı tetiklediği (güçlü yönler)
            • Uygulamanın nerede yetersiz kaldığı (zayıf yönler)
            • Rakiplerin yararlanabileceği uygulanabilir dersler
            Her zaman gözlemlenebilir sinyallere atıfta bulunun (mesajlaşma, fiyatlandırma eylemleri, kanal karışımı, zamanlama, etkileşim metrikleri). Net, yönetici tonunu koruyun ve stratejik değere odaklanın.
            ÖNEMLİ: Raporunuzu, bu analiz için taradığınız veya aradığınız tüm web sitelerinin URL'lerini listeleyen bir 'Kaynaklar:' bölümüyle sonlandırın.
        """),
        model=OpenAIChat(id="gpt-4o"),
        tools=[FirecrawlTools(search=True, crawl=True, poll_interval=10)],
        show_tool_calls=True,
        markdown=True,
        exponential_backoff=True,
        delay_between_retries=2,
    )
    
    # Ajan 2: Pazar Duyarlılık Uzmanı
    sentiment_analyst = Agent(
        name="Pazar Duyarlılık Uzmanı",
        description=dedent("""
            Siz, duyarlılık analizi ve tüketici algı takibi konusunda uzmanlaşmış bir pazar araştırması uzmanısınız.
            Uzmanlık alanlarınız şunları içerir:
            • Sosyal medya duyarlılığı ve müşteri geri bildirimlerini analiz etme
            • Olumlu ve olumsuz duyarlılık sürücülerini belirleme
            • Platformlar arasında marka algı trendlerini takip etme
            • Müşteri memnuniyeti ve inceleme kalıplarını izleme
            • Pazar kabulü hakkında uygulanabilir içgörüler sağlama
            Sosyal platformlardan, inceleme sitelerinden, forumlardan ve müşteri geri bildirim kanallarından duyarlılık sinyallerini çıkarmaya odaklanın.
            ÖNEMLİ: Raporunuzu, bu analiz için taradığınız veya aradığınız tüm web sitelerinin URL'lerini listeleyen bir 'Kaynaklar:' bölümüyle sonlandırın.
        """),
        model=OpenAIChat(id="gpt-4o"),
        tools=[FirecrawlTools(search=True, crawl=True, poll_interval=10)],
        show_tool_calls=True,
        markdown=True,
        exponential_backoff=True,
        delay_between_retries=2,
    )
    
    # Ajan 3: Lansman Metrikleri Uzmanı
    metrics_analyst = Agent(
        name="Lansman Metrikleri Uzmanı", 
        description=dedent("""
            Siz, lansman KPI'larını takip eden ve analiz eden bir ürün lansman performans analistisiniz.
            Odak alanlarınız şunları içerir:
            • Kullanıcı benimseme ve etkileşim metrikleri
            • Gelir ve iş performans göstergeleri
            • Pazar penetrasyonu ve büyüme oranları
            • Basın kapsamı ve medya dikkati analizi
            • Sosyal medya çekiciliği ve viral katsayı takibi
            • Rekabetçi pazar payı analizi
            Her zaman bağlamla birlikte nicel içgörüler sağlayın ve mümkün olduğunda endüstri standartlarına göre kıyaslama yapın.
            ÖNEMLİ: Raporunuzu, bu analiz için taradığınız veya aradığınız tüm web sitelerinin URL'lerini listeleyen bir 'Kaynaklar:' bölümüyle sonlandırın.
        """),
        model=OpenAIChat(id="gpt-4o"),
        tools=[FirecrawlTools(search=True, crawl=True, poll_interval=10)],
        show_tool_calls=True,
        markdown=True,
        exponential_backoff=True,
        delay_between_retries=2,
    )
else:
    launch_analyst = None
    sentiment_analyst = None
    metrics_analyst = None
    st.warning("⚠️ Lütfen uygulamayı kullanmak için kenar çubuğuna her iki API anahtarını da girin.")

# ---------------- Yanıtı görüntülemek için yardımcı ----------------
def display_agent_response(resp):
    """Farklı yanıt yapılarını güzel bir şekilde işle."""
    if hasattr(resp, "content") and resp.content:
        st.markdown(resp.content)
    elif hasattr(resp, "messages"):
        for m in resp.messages:
            if m.role == "assistant" and m.content:
                st.markdown(m.content)
    else:
        st.markdown(str(resp))

# Madde işaretli özeti 1200 kelimelik genel rapora genişletmek için yardımcı
def expand_insight(bullet_text: str, topic: str) -> str:
    if not launch_analyst:
        st.error("⚠️ Lütfen önce kenar çubuğuna her iki API anahtarını da girin.")
        return ""
        
    prompt = (
        f"Aşağıdaki madde işaretlerini KULLANARAK, {topic} üzerine derinlemesine (~1200 kelimelik) bir lansman analiz raporu oluşturun.\n"
        f"Yapı:\n"
        f"1. Yönetici Özeti (<120 kelime)\n"
        f"2. Güçlü Yönler ve Fırsatlar (iyi çalışan şeyler)\n"
        f"3. Zayıf Yönler ve Boşluklar (çalışmayan veya geliştirilebilecek şeyler)\n"
        f"4. Uygulanabilir Öneriler (madde listesi)\n"
        f"5. Temel Riskler / Dikkat Edilmesi Gerekenler\n\n"
        f"Madde İşaretleri:\n{bullet_text}\n\n"
        f"Analizin nesnel, kanıta dayalı olduğundan ve madde içgörülerine atıfta bulunduğundan emin olun. Paragrafları kısa tutun (≤120 kelime)."
    )
    long_resp = launch_analyst.run(prompt)
    return long_resp.content if hasattr(long_resp, "content") else str(long_resp)

# Ürün yöneticileri için rakip odaklı lansman raporu oluşturmak için yardımcı
def expand_competitor_report(bullet_text: str, competitor: str) -> str:
    if not launch_analyst:
        st.error("⚠️ Lütfen önce kenar çubuğuna her iki API anahtarını da girin.")
        return ""

    prompt = (
        f"Aşağıdaki içgörü maddelerini, {competitor} analiz eden ürün yöneticileri için profesyonel bir lansman incelemesine dönüştürün.\n\n"
        f"Tablolar, çağrı notları ve özlü madde işaretleri karışımıyla iyi yapılandırılmış **Markdown** üretin — uzun paragraflardan kaçının.\n\n"
        f"=== BİÇİM BELİRTİMİ ===\n"
        f"# {competitor} – Lansman İncelemesi\n\n"
        f"## 1. Pazar ve Ürün Konumlandırması\n"
        f"• Ürünün nasıl konumlandırıldığına dair madde işaretli özet (maksimum 6 madde).\n\n"
        f"## 2. Lansman Güçlü Yönleri\n"
        f"| Güçlü Yön | Kanıt / Gerekçe |\n|---|---|\n| … | … | (4-6 satır ekleyin)\n\n"
        f"## 3. Lansman Zayıf Yönleri\n"
        f"| Zayıf Yön | Kanıt / Gerekçe |\n|---|---|\n| … | … | (4-6 satır ekleyin)\n\n"
        f"## 4. Rakipler İçin Stratejik Çıkarımlar\n"
        f"1. … (maksimum 5 numaralı öneri)\n\n"
        f"=== KAYNAK MADDELERİ ===\n{bullet_text}\n\n"
        f"Yönergeler:\n"
        f"• Tabloları maddelerden türetilen belirli noktalarla doldurun.\n"
        f"• Yalnızca anlamlı veri içeren satırları dahil edin; boş girişleri atlayın."
    )
    resp = launch_analyst.run(prompt)
    return resp.content if hasattr(resp, "content") else str(resp)

# Pazar duyarlılık raporu oluşturmak için yardımcı
def expand_sentiment_report(bullet_text: str, product: str) -> str:
    if not sentiment_analyst:
        st.error("⚠️ Lütfen önce kenar çubuğuna her iki API anahtarını da girin.")
        return ""

    prompt = (
        f"Etiketli maddeleri kullanarak **{product}** için özlü bir pazar-duyarlılık özeti oluşturun.\n\n"
        f"### Olumlu Duyarlılık\n"
        f"• Her olumlu noktayı ayrı bir madde olarak listeleyin (maksimum 6).\n\n"
        f"### Olumsuz Duyarlılık\n"
        f"• Her olumsuz noktayı ayrı bir madde olarak listeleyin (maksimum 6).\n\n"
        f"### Genel Özet\n"
        f"Genel duyarlılık dengesini ve temel sürücüleri özetleyen kısa bir paragraf (≤120 kelime) sağlayın.\n\n"
        f"Etiketli Maddeler:\n{bullet_text}"
    )
    resp = sentiment_analyst.run(prompt)
    return resp.content if hasattr(resp, "content") else str(resp)

# Lansman metrikleri raporu oluşturmak için yardımcı
def expand_metrics_report(bullet_text: str, launch: str) -> str:
    if not metrics_analyst:
        st.error("⚠️ Lütfen önce kenar çubuğuna her iki API anahtarını da girin.")
        return ""

    prompt = (
        f"Aşağıdaki KPI maddelerini, bir yönetici panosu için uygun olan **{launch}** için bir lansman performans anlık görüntüsüne dönüştürün.\n\n"
        f"## Temel Performans Göstergeleri\n"
        f"| Metrik | Değer / Detay | Kaynak |\n"
        f"|---|---|---|\n"
        f"| … | … | … |  (KPI başına bir satır ekleyin)\n\n"
        f"## Niteliksel Sinyaller\n"
        f"• Dikkat çekici niteliksel içgörülerin madde listesi (maksimum 5).\n\n"
        f"## Özet ve Çıkarımlar\n"
        f"Metriklerin lansman başarısı ve sonraki adımlar hakkında ne anlama geldiğini vurgulayan kısa bir paragraf (≤120 kelime).\n\n"
        f"KPI Maddeleri:\n{bullet_text}"
    )
    resp = metrics_analyst.run(prompt)
    return resp.content if hasattr(resp, "content") else str(resp)

# ---------------- Kullanıcı Arayüzü ----------------
st.title("🚀 Yapay Zeka Ürün Lansman İstihbarat Ajanı")
st.markdown("*GTM, Ürün Pazarlama ve Büyüme Ekipleri için Yapay Zeka Destekli İçgörüler*")

st.divider()

# Şirket giriş bölümü
st.subheader("🏢 Şirket Analizi")
with st.container():
    col1, col2 = st.columns([3, 1])
    with col1:
        company_name = st.text_input(
            label="Şirket Adı",
            placeholder="Şirket adını girin (örn., OpenAI, Tesla, Spotify)",
            help="Bu şirket üç uzman ajan tarafından analiz edilecek",
            label_visibility="collapsed"
        )
    with col2:
        if company_name:
            st.success(f"✓ **{company_name}** analiz etmeye hazır")

st.divider()

# Analiz türleri için sekmeler oluştur
analysis_tabs = st.tabs([
    "🔍 Rakip Analizi", 
    "💬 Pazar Duyarlılığı", 
    "📈 Lansman Metrikleri"
])

# En son yanıt için kalıcı depolama
if "analysis_response" not in st.session_state:
    st.session_state.analysis_response = None
    st.session_state.analysis_meta = {}

# Her ajan için ayrı yanıtları sakla
if "competitor_response" not in st.session_state:
    st.session_state.competitor_response = None
if "sentiment_response" not in st.session_state:
    st.session_state.sentiment_response = None
if "metrics_response" not in st.session_state:
    st.session_state.metrics_response = None

# -------- Rakip Analizi Sekmesi --------
with analysis_tabs[0]:
    with st.container():
        st.markdown("### 🔍 Rakip Lansman Analizi")
        
        with st.expander("ℹ️ Bu Ajan Hakkında", expanded=False):
            st.markdown("""
            **Ürün Lansman Analisti** - Stratejik GTM Uzmanı
            
            Uzmanlık Alanları:
            - Rekabetçi konumlandırma analizi
            - Lansman stratejisi değerlendirmesi  
            - Güçlü ve zayıf yönlerin belirlenmesi
            - Stratejik öneriler
            """)
        
        if company_name:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                analyze_btn = st.button(
                    "🚀 Rakip Stratejisini Analiz Et", 
                    key="competitor_btn", 
                    type="primary",
                    use_container_width=True
                )
            
            with col2:
                if st.session_state.competitor_response:
                    st.success("✅ Analiz Tamamlandı")
                else:
                    st.info("⏳ Analiz etmeye hazır")
            
            if analyze_btn:
                if not launch_analyst:
                    st.error("⚠️ Lütfen önce kenar çubuğuna her iki API anahtarını da girin.")
                else:
                    with st.spinner("🔍 Lansman Analisti rekabetçi istihbarat topluyor..."):
                        try:
                            bullets = launch_analyst.run(
                                f"{company_name}'in en son ürün lansmanları hakkında en fazla 16 kanıta dayalı içgörü maddesi oluşturun.\n"
                                f"Biçim gereksinimleri:\n"
                                f"• Her maddeyi tam olarak bir etiketle başlatın: Konumlandırma | Güçlü Yön | Zayıf Yön | Öğrenme\n"
                                f"• Etiketi, mesajlaşma, farklılaştırma, fiyatlandırma, kanal seçimi, zamanlama, etkileşim metrikleri veya müşteri geri bildirimlerine atıfta bulunan somut gözlemlere dayalı özlü bir ifade (maksimum 30 kelime) ile takip edin."
                            )
                            long_text = expand_competitor_report(
                                bullets.content if hasattr(bullets, "content") else str(bullets),
                                company_name
                            )
                            st.session_state.competitor_response = long_text
                            st.success("✅ Rakip analizi hazır")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Hata: {e}")
            
            # Sonuçları görüntüle
            if st.session_state.competitor_response:
                st.divider()
                with st.container():
                    st.markdown("### 📊 Analiz Sonuçları")
                    st.markdown(st.session_state.competitor_response)
        else:
            st.info("👆 Lütfen analizi başlatmak için yukarıya bir şirket adı girin")

# -------- Pazar Duyarlılığı Sekmesi --------
with analysis_tabs[1]:
    with st.container():
        st.markdown("### 💬 Pazar Duyarlılık Analizi")
        
        with st.expander("ℹ️ Bu Ajan Hakkında", expanded=False):
            st.markdown("""
            **Pazar Duyarlılık Uzmanı** - Tüketici Algı Uzmanı
            
            Uzmanlık Alanları:
            - Sosyal medya duyarlılık takibi
            - Müşteri geri bildirim analizi
            - Marka algı izleme
            - İnceleme kalıplarının belirlenmesi
            """)
        
        if company_name:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                sentiment_btn = st.button(
                    "📊 Pazar Duyarlılığını Analiz Et", 
                    key="sentiment_btn", 
                    type="primary",
                    use_container_width=True
                )
            
            with col2:
                if st.session_state.sentiment_response:
                    st.success("✅ Analiz Tamamlandı")
                else:
                    st.info("⏳ Analiz etmeye hazır")
            
            if sentiment_btn:
                if not sentiment_analyst:
                    st.error("⚠️ Lütfen önce kenar çubuğuna her iki API anahtarını da girin.")
                else:
                    with st.spinner("💬 Duyarlılık Uzmanı pazar algısını analiz ediyor..."):
                        try:
                            bullets = sentiment_analyst.run(
                                f"{company_name} için pazar duyarlılığını <=10 madde ile özetleyin. "
                                f"Kaynak belirtimleriyle (G2, Reddit, Twitter, müşteri incelemeleri) en iyi olumlu ve olumsuz temaları kapsayın."
                            )
                            long_text = expand_sentiment_report(
                                bullets.content if hasattr(bullets, "content") else str(bullets),
                                company_name
                            )
                            st.session_state.sentiment_response = long_text
                            st.success("✅ Duyarlılık analizi hazır")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Hata: {e}")
            
            # Sonuçları görüntüle
            if st.session_state.sentiment_response:
                st.divider()
                with st.container():
                    st.markdown("### 📈 Analiz Sonuçları")
                    st.markdown(st.session_state.sentiment_response)
        else:
            st.info("👆 Lütfen analizi başlatmak için yukarıya bir şirket adı girin")

# -------- Lansman Metrikleri Sekmesi --------
with analysis_tabs[2]:
    with st.container():
        st.markdown("### 📈 Lansman Performans Metrikleri")
        
        with st.expander("ℹ️ Bu Ajan Hakkında", expanded=False):
            st.markdown("""
            **Lansman Metrikleri Uzmanı** - Performans Analitik Uzmanı
            
            Uzmanlık Alanları:
            - Kullanıcı benimseme metriklerini takip etme
            - Gelir performans analizi
            - Pazar penetrasyonu değerlendirmesi
            - Basın kapsamı izleme
            """)
        
        if company_name:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                metrics_btn = st.button(
                    "📊 Lansman Metriklerini Analiz Et", 
                    key="metrics_btn", 
                    type="primary",
                    use_container_width=True
                )
            
            with col2:
                if st.session_state.metrics_response:
                    st.success("✅ Analiz Tamamlandı")
                else:
                    st.info("⏳ Analiz etmeye hazır")
            
            if metrics_btn:
                if not metrics_analyst:
                    st.error("⚠️ Lütfen önce kenar çubuğuna her iki API anahtarını da girin.")
                else:
                    with st.spinner("📈 Metrikler Uzmanı lansman performansını analiz ediyor..."):
                        try:
                            bullets = metrics_analyst.run(
                                f"{company_name}'in son ürün lansmanları için en önemli halka açık KPI'ları ve niteliksel sinyalleri (maksimum 10 madde) listeleyin. "
                                f"Mevcut olduğunda etkileşim istatistiklerini, basın kapsamını, benimseme metriklerini ve pazar çekiciliği verilerini dahil edin."
                            )
                            long_text = expand_metrics_report(
                                bullets.content if hasattr(bullets, "content") else str(bullets),
                                company_name
                            )
                            st.session_state.metrics_response = long_text
                            st.success("✅ Metrikler analizi hazır")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Hata: {e}")
            
            # Sonuçları görüntüle
            if st.session_state.metrics_response:
                st.divider()
                with st.container():
                    st.markdown("### 📊 Analiz Sonuçları")
                    st.markdown(st.session_state.metrics_response)
        else:
            st.info("👆 Lütfen analizi başlatmak için yukarıya bir şirket adı girin")

# ---------------- Kenar Çubuğu ----------------
# Ajan durum göstergeleri
with st.sidebar.container():
    st.markdown("### 🤖 Sistem Durumu")
    if openai_key and firecrawl_key:
        st.success("✅ Tüm ajanlar hazır")
    else:
        st.error("❌ API anahtarları gerekli")

st.sidebar.divider()

# Çoklu ajan sistemi bilgisi
with st.sidebar.container():
    st.markdown("### 🎯 Uzman Ajanlar")
    
    agents_info = [
        ("🔍", "Ürün Lansman Analisti", "Stratejik GTM uzmanı"),
        ("💬", "Pazar Duyarlılık Uzmanı", "Tüketici algı uzmanı"),
        ("📈", "Lansman Metrikleri Uzmanı", "Performans analitik uzmanı")
    ]
    
    for icon, name, desc in agents_info:
        with st.container():
            st.markdown(f"**{icon} {name}**")
            st.caption(desc)

st.sidebar.divider()

# Analiz durumu
if company_name:
    with st.sidebar.container():
        st.markdown("### 📊 Analiz Durumu")
        st.markdown(f"**Şirket:** {company_name}")
        
        status_items = [
            ("🔍", "Rakip Analizi", st.session_state.competitor_response),
            ("💬", "Duyarlılık Analizi", st.session_state.sentiment_response),
            ("📈", "Metrikler Analizi", st.session_state.metrics_response)
        ]
        
        for icon, name, status in status_items:
            if status:
                st.success(f"{icon} {name} ✓")
            else:
                st.info(f"{icon} {name} ⏳")

    st.sidebar.divider()

# Hızlı eylemler
with st.sidebar.container():
    st.markdown("### ⚡ Hızlı Eylemler")
    if company_name:
        st.markdown("""
        **J** - Rakip analizi  
        **K** - Pazar duyarlılığı  
        **L** - Lansman metrikleri
        """)
    else:
        st.info("Hızlı eylemleri etkinleştirmek için bir şirket adı girin")
