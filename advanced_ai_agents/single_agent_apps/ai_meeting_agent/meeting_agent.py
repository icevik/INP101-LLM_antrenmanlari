import streamlit as st
from crewai import Agent, Task, Crew, LLM
from crewai.process import Process
from crewai_tools import SerperDevTool
import os

# Streamlit uygulama kurulumu
st.set_page_config(page_title="AI Toplantı Asistanı 📝", layout="wide")
st.title("AI Toplantı Hazırlık Asistanı 📝")

# API anahtarları için kenar çubuğu
st.sidebar.header("API Anahtarları")
anthropic_api_key = st.sidebar.text_input("Anthropic API Anahtarı", type="password")
serper_api_key = st.sidebar.text_input("Serper API Anahtarı", type="password")

# Tüm API anahtarlarının ayarlanıp ayarlanmadığını kontrol et
if anthropic_api_key and serper_api_key:
    # API anahtarlarını ortam değişkenleri olarak ayarla
    os.environ["ANTHROPIC_API_KEY"] = anthropic_api_key
    os.environ["SERPER_API_KEY"] = serper_api_key

    claude = LLM(model="claude-3-5-sonnet-20240620", temperature= 0.7, api_key=anthropic_api_key)
    search_tool = SerperDevTool()

    # Giriş alanları
    company_name = st.text_input("Şirket adını girin:")
    meeting_objective = st.text_input("Toplantı amacını girin:")
    attendees = st.text_area("Katılımcıları ve rollerini girin (her satıra bir tane):")
    meeting_duration = st.number_input("Toplantı süresini girin (dakika cinsinden):", min_value=15, max_value=180, value=60, step=15)
    focus_areas = st.text_input("Özel odak alanlarını veya endişeleri girin:")

    # Ajanları tanımla
    context_analyzer = Agent(
        role='Toplantı Bağlam Uzmanı',
        goal='Toplantı için önemli arka plan bilgilerini analiz et ve özetle',
        backstory='Karmaşık iş bağlamlarını hızlıca anlama ve kritik bilgileri belirleme konusunda uzmansınız.',
        verbose=True,
        allow_delegation=False,
        llm=claude,
        tools=[search_tool]
    )

    industry_insights_generator = Agent(
        role='Sektör Uzmanı',
        goal='Derinlemesine sektör analizi sağla ve önemli trendleri belirle',
        backstory='Yükselen trendleri ve fırsatları tespit etme konusunda uzman bir sektör analistisiniz.',
        verbose=True,
        allow_delegation=False,
        llm=claude,
        tools=[search_tool]
    )

    strategy_formulator = Agent(
        role='Toplantı Stratejisti',
        goal='Özelleştirilmiş bir toplantı stratejisi ve detaylı gündem geliştir',
        backstory='Yüksek etkili stratejiler ve gündemler oluşturmada usta bir toplantı planlayıcısısınız.',
        verbose=True,
        allow_delegation=False,
        llm=claude,
    )

    executive_briefing_creator = Agent(
        role='İletişim Uzmanı',
        goal='Bilgileri özlü ve etkili brifinglere dönüştür',
        backstory='Karmaşık bilgileri net, uygulanabilir içgörülere dönüştürmede uzman bir iletişimcisiniz.',
        verbose=True,
        allow_delegation=False,
        llm=claude,
    )

    # Görevleri tanımla
    context_analysis_task = Task(
        description=f"""
        {company_name} ile yapılacak toplantının bağlamını analiz et, şunları göz önünde bulundurarak:
        1. Toplantı amacı: {meeting_objective}
        2. Katılımcılar: {attendees}
        3. Toplantı süresi: {meeting_duration} dakika
        4. Özel odak alanları veya endişeler: {focus_areas}

        {company_name} hakkında kapsamlı araştırma yap, şunları dahil ederek:
        1. Son haberler ve basın bültenleri
        2. Ana ürünler veya hizmetler
        3. Büyük rakipler

        Bulgularınızın kapsamlı bir özetini sunun, toplantı bağlamı için en ilgili bilgileri vurgulayarak.
        Çıktınızı uygun başlıklar ve alt başlıklarla markdown formatında biçimlendirin.
        """,
        agent=context_analyzer,
        expected_output="Toplantı bağlamı ve şirket arka planının detaylı bir analizi, son gelişmeler, finansal performans ve toplantı amacıyla ilgili bilgiler dahil, başlıklar ve alt başlıklarla markdown formatında biçimlendirilmiş."
    )

    industry_analysis_task = Task(
        description=f"""
        {company_name} için bağlam analizi ve toplantı amacına dayanarak: {meeting_objective}, derinlemesine bir sektör analizi sağlayın:
        1. Sektördeki önemli trendleri ve gelişmeleri belirleyin
        2. Rekabet ortamını analiz edin
        3. Potansiyel fırsatları ve tehditleri vurgulayın
        4. Pazar konumlandırması hakkında içgörüler sağlayın

        Analizin toplantı amacı ve katılımcıların rollerine uygun olduğundan emin olun.
        Çıktınızı uygun başlıklar ve alt başlıklarla markdown formatında biçimlendirin.
        """,
        agent=industry_insights_generator,
        expected_output="Kapsamlı bir sektör analiz raporu, trendler, rekabet ortamı, fırsatlar, tehditler ve toplantı amacı için ilgili içgörüler dahil, başlıklar ve alt başlıklarla markdown formatında biçimlendirilmiş."
    )

    strategy_development_task = Task(
        description=f"""
        Bağlam analizi ve sektör içgörülerini kullanarak, {company_name} ile yapılacak {meeting_duration} dakikalık toplantı için özelleştirilmiş bir toplantı stratejisi ve detaylı gündem geliştirin. Şunları dahil edin:
        1. Her bölüm için net hedefleri olan zamanlanmış bir gündem
        2. Her gündem maddesi için ana konuşma noktaları
        3. Her bölüm için önerilen konuşmacılar veya liderler
        4. Potansiyel tartışma konuları ve konuşmayı yönlendirecek sorular
        5. Özel odak alanlarını ve endişeleri ele almak için stratejiler: {focus_areas}

        Strateji ve gündemin toplantı amacıyla uyumlu olduğundan emin olun: {meeting_objective}
        Çıktınızı uygun başlıklar ve alt başlıklarla markdown formatında biçimlendirin.
        """,
        agent=strategy_formulator,
        expected_output="Detaylı bir toplantı stratejisi ve zamanlanmış gündem, hedefler, ana konuşma noktaları ve özel odak alanlarını ele almak için stratejiler dahil, başlıklar ve alt başlıklarla markdown formatında biçimlendirilmiş."
    )

    executive_brief_task = Task(
        description=f"""
        {company_name} ile yapılacak toplantı için tüm toplanan bilgileri kapsamlı ancak özlü bir yönetici brifingine dönüştürün. Aşağıdaki bileşenleri oluşturun:

        1. Aşağıdakileri içeren detaylı bir tek sayfalık yönetici özeti:
           - Toplantı amacının net ifadesi
           - Ana katılımcıların ve rollerinin listesi
           - {company_name} ve ilgili sektör bağlamı hakkında kritik arka plan noktaları
           - Toplantı amacıyla uyumlu en önemli 3-5 stratejik hedef
           - Toplantı yapısı ve ele alınacak ana konuların kısa bir genel bakışı

        2. Her biri şunlarla desteklenen ana konuşma noktalarının derinlemesine bir listesi:
           - İlgili veriler veya istatistikler
           - Spesifik örnekler veya vaka çalışmaları
           - Şirketin mevcut durumu veya zorluklarıyla bağlantı

        3. Potansiyel soruları öngörün ve hazırlanın:
           - Katılımcıların rollerine ve toplantı amacına dayalı olası soruları listeleyin
           - Her soru için düşünceli, veri odaklı yanıtlar hazırlayın
           - Gerekebilecek destekleyici bilgileri veya ek bağlamı dahil edin

        4. Stratejik öneriler ve sonraki adımlar:
           - Analize dayalı 3-5 uygulanabilir öneri sağlayın
           - Uygulama veya takip için net sonraki adımları belirleyin
           - Ana eylemler için zaman çizelgeleri veya son tarihler önerin
           - Potansiyel zorlukları veya engelleri belirleyin ve azaltma stratejileri önerin

        Brifingin kapsamlı ancak özlü, yüksek düzeyde uygulanabilir ve toplantı amacıyla tam olarak uyumlu olduğundan emin olun: {meeting_objective}. Belge, toplantı sırasında kolay gezinme ve hızlı referans için yapılandırılmalıdır.
        Çıktınızı uygun başlıklar ve alt başlıklarla markdown formatında biçimlendirin.
        """,
        agent=executive_briefing_creator,
        expected_output="Özet, ana konuşma noktaları, S&A hazırlığı ve stratejik öneriler dahil kapsamlı bir yönetici brifingi, uygun yerlerde ana başlıklar (H1), bölüm başlıkları (H2) ve alt bölüm başlıkları (H3) ile markdown formatında biçimlendirilmiş. Ana bilgiler için madde işaretleri, numaralı listeler ve vurgu (kalın/italik) kullanın."
    )

    # Ekibi oluştur
    meeting_prep_crew = Crew(
        agents=[context_analyzer, industry_insights_generator, strategy_formulator, executive_briefing_creator],
        tasks=[context_analysis_task, industry_analysis_task, strategy_development_task, executive_brief_task],
        verbose=True,
        process=Process.sequential
    )

    # Kullanıcı düğmeye tıkladığında ekibi çalıştır
    if st.button("Toplantıyı Hazırla"):
        with st.spinner("AI ajanları toplantınızı hazırlıyor..."):
            result = meeting_prep_crew.kickoff()        
        st.markdown(result)

    st.sidebar.markdown("""
    ## Bu uygulamayı nasıl kullanılır:
    1. Kenar çubuğuna API anahtarlarınızı girin.
    2. Toplantı hakkında istenen bilgileri sağlayın.
    3. Kapsamlı toplantı hazırlık paketinizi oluşturmak için 'Toplantıyı Hazırla'ya tıklayın.

    AI ajanları birlikte çalışarak:
    - Toplantı bağlamını ve şirket arka planını analiz edecek
    - Sektör içgörüleri ve trendler sağlayacak
    - Özelleştirilmiş bir toplantı stratejisi ve gündem geliştirecek
    - Ana konuşma noktalarıyla bir yönetici brifingi oluşturacak

    Bu işlem birkaç dakika sürebilir. Lütfen sabırlı olun!
    """)
else:
    st.warning("Lütfen devam etmeden önce kenar çubuğuna tüm API anahtarlarını girin.")