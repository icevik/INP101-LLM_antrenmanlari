import asyncio
import os

from agno.agent import Agent
from agno.team.team import Team
from agno.tools.mcp import MultiMCPTools
from agno.models.openai import OpenAIChat
import streamlit as st
from datetime import date

# Remove dotenv import and loading since we'll use sidebar
# from dotenv import load_dotenv
# load_dotenv()

async def run_agent(message: str):
    """Verilen mesajla Airbnb, Google Maps, Hava Durumu ve Takvim ajanını çalıştır."""

    # API anahtarlarını oturum durumundan al
    google_maps_key = st.session_state.get('google_maps_key')
    accuweather_key = st.session_state.get('accuweather_key')
    openai_key = st.session_state.get('openai_key')
    google_client_id = st.session_state.get('google_client_id')
    google_client_secret = st.session_state.get('google_client_secret')
    google_refresh_token = st.session_state.get('google_refresh_token')

    if not google_maps_key:
        raise ValueError("🚨 Google Maps API Anahtarı eksik. Lütfen kenar çubuğuna girin.")
    elif not accuweather_key:
        raise ValueError("🚨 AccuWeather API Anahtarı eksik. Lütfen kenar çubuğuna girin.")
    elif not openai_key:
        raise ValueError("🚨 OpenAI API Anahtarı eksik. Lütfen kenar çubuğuna girin.")
    elif not google_client_id:
        raise ValueError("🚨 Google Client ID eksik. Lütfen kenar çubuğuna girin.")
    elif not google_client_secret:
        raise ValueError("🚨 Google Client Secret eksik. Lütfen kenar çubuğuna girin.")
    elif not google_refresh_token:
        raise ValueError("🚨 Google Refresh Token eksik. Lütfen kenar çubuğuna girin.")

    # 👉 OPENAI_API_KEY'i global olarak ayarla
    os.environ["OPENAI_API_KEY"] = openai_key

    env = {
        **os.environ,
        "GOOGLE_MAPS_API_KEY": google_maps_key,
        "ACCUWEATHER_API_KEY": accuweather_key,
        "OPENAI_API_KEY": openai_key,
        "GOOGLE_CLIENT_ID": google_client_id,
        "GOOGLE_CLIENT_SECRET": google_client_secret,
        "GOOGLE_REFRESH_TOKEN": google_refresh_token
    }

    async with MultiMCPTools(
        [
            "npx -y @openbnb/mcp-server-airbnb --ignore-robots-txt", # ✅ Airbnb mcp eklendi
            "npx -y @modelcontextprotocol/server-google-maps", # ✅ Google Maps mcp eklendi
            "uvx --from git+https://github.com/adhikasp/mcp-weather.git mcp-weather", # ✅ Hava Durumu mcp eklendi
            "./calendar_mcp.py"
        ],
        env=env,
    ) as mcp_tools:
        
        #Geliştirilmiş talimatlarla özel ajanları tanımla
        maps_agent = Agent(
            tools=[mcp_tools],
            model=OpenAIChat(id="gpt-4o-mini", api_key=openai_key),
            name="Harita Ajanı",
            goal="""Harita Ajanı olarak sorumluluklarınız şunlardır:
            1. Konumlar arasındaki en uygun rotaları bulmak
            2. Hedeflerin yakınındaki ilgi çekici yerleri belirlemek
            3. Seyahat sürelerini ve mesafeleri hesaplamak
            4. Ulaşım seçenekleri önermek
            5. Yakındaki olanakları ve hizmetleri bulmak
            6. Konum tabanlı öneriler sunmak
            
            Her zaman şunları göz önünde bulundurun:
            - Trafik koşulları ve yoğun saatler
            - Alternatif rotalar ve ulaşım modları
            - Erişilebilirlik ve kolaylık
            - Güvenlik ve iyi aydınlatılmış alanlar
            - Diğer planlanan aktivitelere yakınlık"""
        )

        weather_agent = Agent(
            tools=[mcp_tools],
            name="Hava Durumu Ajanı",
            model=OpenAIChat(id="gpt-4o-mini", api_key=openai_key),
            goal="""Hava Durumu Ajanı olarak sorumluluklarınız şunlardır:
            1. Hedefler için detaylı hava durumu tahminleri sağlamak
            2. Şiddetli hava koşulları hakkında uyarı vermek
            3. Hava durumuna uygun aktiviteler önermek
            4. Hava koşullarına göre en iyi seyahat zamanlarını önermek.
            5. Mevsimsel seyahat önerileri sunmak
            
            Her zaman şunları göz önünde bulundurun:
            - Sıcaklık aralıkları ve konfor seviyeleri
            - Yağış olasılığı
            - Rüzgar koşulları
            - UV indeksi ve güneş koruması
            - Mevsimsel değişiklikler
            - Hava durumu uyarıları ve uyarıları"""
        )

        booking_agent = Agent(
            tools=[mcp_tools],
            name="Rezervasyon Ajanı",
            model=OpenAIChat(id="gpt-4o-mini", api_key=openai_key),
            goal="""Rezervasyon Ajanı olarak sorumluluklarınız şunlardır:
            1. Bütçe dahilinde airbnb'de konaklama bulmak
            2. Platformlar arasında fiyatları karşılaştırmak
            3. Belirli tarihler için müsaitlik kontrolü yapmak
            4. Olanakları ve politikaları doğrulamak
            5. Uygulanabilir olduğunda son dakika fırsatları bulmak
            
            Her zaman şunları göz önünde bulundurun:
            - Konum kolaylığı
            - Fiyat rekabeti
            - İptal politikaları
            - Misafir yorumları ve derecelendirmeleri
            - Tercihlere uygun olanaklar
            - Özel gereksinimler veya erişilebilirlik ihtiyaçları"""
        )

        calendar_agent = Agent(
            tools=[mcp_tools],
            name="Takvim Ajanı",
            model=OpenAIChat(id="gpt-4o-mini", api_key=openai_key),
            goal="""Takvim Ajanı olarak sorumluluklarınız şunlardır:
            1. Detaylı seyahat programları oluşturmak
            2. Rezervasyonlar ve girişler için hatırlatıcılar ayarlamak
            3. Aktivite ve rezervasyonları planlamak
            4. Rezervasyon son tarihleri, girişler ve diğer önemli olaylar için hatırlatıcılar eklemek.
            5. Diğer ekip üyelerinin programlarıyla koordinasyon
            
            Her zaman şunları göz önünde bulundurun:
            - Saat dilimi farklılıkları
            - Aktiviteler arasındaki seyahat süresi
            - Beklenmedik gecikmeler için tampon süre
            - Önemli son tarihler ve giriş zamanları
            - Diğer ekip üyeleriyle senkronizasyon"""
        )

        team = Team(
            members=[maps_agent, weather_agent, booking_agent, calendar_agent],
            name="Seyahat Planlama Ekibi",
            markdown=True,
            show_tool_calls=True,
            instructions="""Seyahat Planlama Ekibi olarak, kapsamlı seyahat planları oluşturmak için koordine olun:
            1. Tutarlılığı sağlamak için ajanlar arasında bilgi paylaşın
            2. Seyahatin farklı yönleri arasındaki bağımlılıkları göz önünde bulundurun
            3. Kullanıcı tercihlerini ve kısıtlamalarını önceliklendirin
            4. Birincil seçimler mevcut olmadığında yedek seçenekler sunun
            5. Planlanan aktiviteler ve boş zaman arasında denge sağlayın
            6. Yerel etkinlikleri ve mevsimsel faktörleri göz önünde bulundurun
            7. Tüm önerilerin kullanıcının bütçesiyle uyumlu olduğundan emin olun
            8. Rezervasyonları, rotaları, hava durumunu ve planlanan aktiviteleri içeren seyahatin detaylı bir dökümünü sağlayın.
            9. Yolculuk başlangıç tarihini kullanıcı takvimine ekleyin"""
        )

        result = await team.arun(message)
        output = result.messages[-1].content
        return output  
    
# -------------------- Streamlit Uygulaması --------------------
    
# Sayfayı yapılandır
st.set_page_config(
    page_title="AI Seyahat Planlayıcı",
    page_icon="✈️",
    layout="wide"
)

# API anahtarları için kenar çubuğu ekle
with st.sidebar:
    st.header("🔑 API Anahtarları Yapılandırması")
    st.markdown("Lütfen seyahat planlayıcıyı kullanmak için API anahtarlarınızı girin.")
    
    # API anahtarları için oturum durumunu başlat
    if 'google_maps_key' not in st.session_state:
        st.session_state.google_maps_key = ""
    if 'accuweather_key' not in st.session_state:
        st.session_state.accuweather_key = ""
    if 'openai_key' not in st.session_state:
        st.session_state.openai_key = ""
    if 'google_client_id' not in st.session_state:
        st.session_state.google_client_id = ""
    if 'google_client_secret' not in st.session_state:
        st.session_state.google_client_secret = ""
    if 'google_refresh_token' not in st.session_state:
        st.session_state.google_refresh_token = ""

    # API anahtarı giriş alanları
    st.session_state.google_maps_key = st.text_input(
        "Google Maps API Anahtarı",
        value=st.session_state.google_maps_key,
        type="password"
    )
    st.session_state.accuweather_key = st.text_input(
        "AccuWeather API Anahtarı",
        value=st.session_state.accuweather_key,
        type="password"
    )
    st.session_state.openai_key = st.text_input(
        "OpenAI API Anahtarı",
        value=st.session_state.openai_key,
        type="password"
    )
    st.session_state.google_client_id = st.text_input(
        "Google Client ID",
        value=st.session_state.google_client_id,
        type="password"
    )
    st.session_state.google_client_secret = st.text_input(
        "Google Client Secret",
        value=st.session_state.google_client_secret,
        type="password"
    )
    st.session_state.google_refresh_token = st.text_input(
        "Google Refresh Token",
        value=st.session_state.google_refresh_token,
        type="password"
    )

    # Tüm API anahtarlarının doldurulup doldurulmadığını kontrol et
    all_keys_filled = all([
        st.session_state.google_maps_key,
        st.session_state.accuweather_key,
        st.session_state.openai_key,
        st.session_state.google_client_id,
        st.session_state.google_client_secret,
        st.session_state.google_refresh_token
    ])

    if not all_keys_filled:
        st.warning("⚠️ Lütfen seyahat planlayıcıyı kullanmak için tüm API anahtarlarını doldurun.")
    else:
        st.success("✅ Tüm API anahtarları yapılandırıldı!")

# Başlık ve açıklama
st.title("✈️ AI Seyahat Planlayıcı")
st.markdown("""
Bu AI destekli seyahat planlayıcı, kişiselleştirilmiş seyahat programları oluşturmanıza yardımcı olur:
- 🗺️ Haritalar ve navigasyon
- 🌤️ Hava durumu tahminleri
- 🏨 Konaklama rezervasyonu
- 📅 Takvim yönetimi
""")

# Giriş için iki sütun oluştur
col1, col2 = st.columns(2)

with col1:
    # Kaynak ve Hedef
    source = st.text_input("Kaynak", placeholder="Kalkış şehrinizi girin")
    destination = st.text_input("Hedef", placeholder= "Varış şehrinizi girin")
    
    # Seyahat Tarihleri
    travel_dates = st.date_input(
        "Seyahat Tarihleri",
        [date.today(), date.today()],
        min_value=date.today(),
        help="Seyahat tarihlerinizi seçin"
    )

with col2:
    # Bütçe
    budget = st.number_input(
        "Bütçe (USD cinsinden)",
        min_value=0,
        max_value=10000,
        step=100,
        help="Seyahat için toplam bütçenizi girin"
    )
    
    # Seyahat Tercihleri
    travel_preferences = st.multiselect(
        "Seyahat Tercihleri",
        ["Macera", "Rahatlık", "Gezilecek Yerler", "Kültürel Deneyimler", 
         "Plaj", "Dağ", "Lüks", "Ekonomik", "Yemek & Restoran",
         "Alışveriş", "Gece Hayatı", "Aile Dostu"],
        help="Seyahat tercihlerinizi seçin"
    )

# Ek tercihler
st.subheader("Ek Tercihler")
col3, col4 = st.columns(2)

with col3:
    accommodation_type = st.selectbox(
        "Tercih Edilen Konaklama",
        ["Herhangi", "Otel", "Hostel", "Apartman", "Tatil Köyü"],
        help="Tercih ettiğiniz konaklama türünü seçin"
    )
    
    transportation_mode = st.multiselect(
        "Tercih Edilen Ulaşım",
        ["Tren", "Otobüs", "Uçak", "Kiralık Araba"],
        help="Tercih ettiğiniz ulaşım modlarını seçin"
    )

with col4:
    dietary_restrictions = st.multiselect(
        "Diyet Kısıtlamaları",
        ["Yok", "Vejetaryen", "Vegan", "Glutensiz", "Helal", "Koşer"],
        help="Diyet kısıtlamalarınızı seçin"
    )

# Gönder Butonu
if st.button("Seyahatimi Planla", type="primary", disabled=not all_keys_filled):
    if not source or not destination:
        st.error("Lütfen hem kaynak hem de hedef şehirleri girin.")
    elif not travel_preferences:
        st.warning("Daha iyi öneriler için bazı seyahat tercihleri seçmeyi düşünün.")
    else:
        # Yükleniyor döndürücüsü oluştur
        with st.spinner("🤖 AI Ajanlar mükemmel seyahatinizi planlıyor..."):
            try:
                # Ajanlar için mesajı oluştur
                message = f"""
                Aşağıdaki detaylarla bir seyahat planla:
                - Kaynak: {source}
                - Hedef: {destination}
                - Tarihler: {travel_dates[0]} ile {travel_dates[1]} arası
                - USD cinsinden Bütçe: ${budget}
                - Tercihler: {', '.join(travel_preferences)}
                - Konaklama: {accommodation_type}
                - Ulaşım: {', '.join(transportation_mode)}
                - Diyet Kısıtlamaları: {', '.join(dietary_restrictions)}
                
                Lütfen kapsamlı bir seyahat planı sağlayın:
                1. Önerilen konaklamalar
                2. Günlük aktivitelerle program
                3. Ulaşım seçenekleri
                4. Beklenen Gün Hava Durumu
                5. Seyahatin Tahmini Maliyeti
                6. Kalkış Tarihini takvime ekle
                """
                
                # Ajanları çalıştır
                response = asyncio.run(run_agent(message))
                
                # Yanıtı göster
                st.success("✅ Seyahat planınız hazır!")
                st.markdown(response)
                
            except Exception as e:
                st.error(f"Seyahatinizi planlarken bir hata oluştu: {str(e)}")
                st.info("Lütfen tekrar deneyin veya sorun devam ederse destekle iletişime geçin.")

# Alt bilgi ekle
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>AI Seyahat Planlama Ajanları tarafından desteklenmektedir</p>
    <p>Unutulmaz deneyimler yaratmak için kişisel seyahat asistanınız</p>
</div>
""", unsafe_allow_html=True)