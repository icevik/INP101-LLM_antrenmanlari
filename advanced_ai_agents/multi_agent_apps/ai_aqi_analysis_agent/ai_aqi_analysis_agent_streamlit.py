from typing import Dict, Optional
from dataclasses import dataclass
from pydantic import BaseModel, Field
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from firecrawl import FirecrawlApp
import streamlit as st

class AQIResponse(BaseModel):
    success: bool
    data: Dict[str, float]
    status: str
    expiresAt: str

class ExtractSchema(BaseModel):
    aqi: float = Field(description="Hava Kalitesi İndeksi")
    temperature: float = Field(description="Sıcaklık (Celsius)")
    humidity: float = Field(description="Nem yüzdesi")
    wind_speed: float = Field(description="Rüzgar hızı (km/saat)")
    pm25: float = Field(description="2.5 mikrometre partikül madde")
    pm10: float = Field(description="10 mikrometre partikül madde")
    co: float = Field(description="Karbon Monoksit seviyesi")

@dataclass
class UserInput:
    city: str
    state: str
    country: str
    medical_conditions: Optional[str]
    planned_activity: str

class AQIAnalyzer:
    
    def __init__(self, firecrawl_key: str) -> None:
        self.firecrawl = FirecrawlApp(api_key=firecrawl_key)
    
    def _format_url(self, country: str, state: str, city: str) -> str:
        """Konuma göre URL formatla, eyalet olan ve olmayan durumları yönet"""
        country_clean = country.lower().replace(' ', '-')
        city_clean = city.lower().replace(' ', '-')
        
        if not state or state.lower() == 'none':
            return f"https://www.aqi.in/dashboard/{country_clean}/{city_clean}"
        
        state_clean = state.lower().replace(' ', '-')
        return f"https://www.aqi.in/dashboard/{country_clean}/{state_clean}/{city_clean}"
    
    def fetch_aqi_data(self, city: str, state: str, country: str) -> Dict[str, float]:
        """Firecrawl kullanarak AQI verilerini getir"""
        try:
            url = self._format_url(country, state, city)
            st.info(f"URL'ye erişiliyor: {url}")
            
            response = self.firecrawl.extract(
                urls=[f"{url}/*"],
                params={
                    'prompt': 'Sayfadan mevcut gerçek zamanlı AQI, sıcaklık, nem, rüzgar hızı, PM2.5, PM10 ve CO seviyelerini çıkar. Ayrıca verinin zaman damgasını da çıkar.',
                    'schema': ExtractSchema.model_json_schema()
                }
            )
            
            aqi_response = AQIResponse(**response)
            if not aqi_response.success:
                raise ValueError(f"AQI verisi alınamadı: {aqi_response.status}")
            
            with st.expander("📦 Ham AQI Verisi", expanded=True):
                st.json({
                    "erişilen_url": url,
                    "zaman_damgası": aqi_response.expiresAt,
                    "veri": aqi_response.data
                })
                
                st.warning("""
                    ⚠️ Not: Gösterilen veriler web sitesindeki gerçek zamanlı değerlerle eşleşmeyebilir. 
                    Bunun nedenleri:
                    - Firecrawl'da önbelleğe alınmış veri
                    - Hız sınırlaması
                    - Web sitesi güncellemelerinin yakalanmaması
                    
                    Gerçek zamanlı değerler için sayfayı yenilemeyi veya web sitesini doğrudan kontrol etmeyi düşünün.
                """)
                
            return aqi_response.data
            
        except Exception as e:
            st.error(f"AQI verisi alınırken hata oluştu: {str(e)}")
            return {
                'aqi': 0,
                'temperature': 0,
                'humidity': 0,
                'wind_speed': 0,
                'pm25': 0,
                'pm10': 0,
                'co': 0
            }

class HealthRecommendationAgent:
    
    def __init__(self, openai_key: str) -> None:
        self.agent = Agent(
            model=OpenAIChat(
                id="gpt-4o",
                name="Sağlık Önerileri Ajanı",
                api_key=openai_key
            )
        )
    
    def get_recommendations(
        self,
        aqi_data: Dict[str, float],
        user_input: UserInput
    ) -> str:
        prompt = self._create_prompt(aqi_data, user_input)
        response = self.agent.run(prompt)
        return response.content
    
    def _create_prompt(self, aqi_data: Dict[str, float], user_input: UserInput) -> str:
        return f"""
        {user_input.city}, {user_input.state}, {user_input.country} konumundaki aşağıdaki hava kalitesi koşullarına göre:
        - Genel AQI: {aqi_data['aqi']}
        - PM2.5 Seviyesi: {aqi_data['pm25']} µg/m³
        - PM10 Seviyesi: {aqi_data['pm10']} µg/m³
        - CO Seviyesi: {aqi_data['co']} ppb
        
        Hava durumu koşulları:
        - Sıcaklık: {aqi_data['temperature']}°C
        - Nem: {aqi_data['humidity']}%
        - Rüzgar Hızı: {aqi_data['wind_speed']} km/saat
        
        Kullanıcı Bağlamı:
        - Sağlık Durumu: {user_input.medical_conditions or 'Yok'}
        - Planlanan Aktivite: {user_input.planned_activity}
        **Kapsamlı Sağlık Önerileri:**
        1. **Mevcut Hava Kalitesinin Sağlığa Etkisi:**
        2. **Planlanan Aktivite İçin Gerekli Güvenlik Önlemleri:**
        3. **Planlanan Aktivitenin Uygunluğu:**
        4. **Aktiviteyi Gerçekleştirmek İçin En İyi Zaman:**
        """

def analyze_conditions(
    user_input: UserInput,
    api_keys: Dict[str, str]
) -> str:
    aqi_analyzer = AQIAnalyzer(firecrawl_key=api_keys['firecrawl'])
    health_agent = HealthRecommendationAgent(openai_key=api_keys['openai'])
    
    aqi_data = aqi_analyzer.fetch_aqi_data(
        city=user_input.city,
        state=user_input.state,
        country=user_input.country
    )
    
    return health_agent.get_recommendations(aqi_data, user_input)

def initialize_session_state():
    if 'api_keys' not in st.session_state:
        st.session_state.api_keys = {
            'firecrawl': '',
            'openai': ''
        }

def setup_page():
    st.set_page_config(
        page_title="Hava Kalitesi Analiz Ajanı",
        page_icon="🌍",
        layout="wide"
    )
    
    st.title("🌍 Hava Kalitesi Analiz Ajanı")
    st.info("Hava kalitesi koşullarına göre kişiselleştirilmiş sağlık önerileri alın.")

def render_sidebar():
    """API yapılandırması ile kenar çubuğunu oluştur"""
    with st.sidebar:
        st.header("🔑 API Yapılandırması")
        
        new_firecrawl_key = st.text_input(
            "Firecrawl API Anahtarı",
            type="password",
            value=st.session_state.api_keys['firecrawl'],
            help="Firecrawl API anahtarınızı girin"
        )
        new_openai_key = st.text_input(
            "OpenAI API Anahtarı",
            type="password",
            value=st.session_state.api_keys['openai'],
            help="OpenAI API anahtarınızı girin"
        )
        
        if (new_firecrawl_key and new_openai_key and
            (new_firecrawl_key != st.session_state.api_keys['firecrawl'] or 
             new_openai_key != st.session_state.api_keys['openai'])):
            st.session_state.api_keys.update({
                'firecrawl': new_firecrawl_key,
                'openai': new_openai_key
            })
            st.success("✅ API anahtarları güncellendi!")

def render_main_content():
    st.header("📍 Location Details")
    col1, col2 = st.columns(2)
    
    with col1:
        city = st.text_input("City", placeholder="e.g., Mumbai")
        state = st.text_input("State", placeholder="If it's a Union Territory or a city in the US, leave it blank")
        country = st.text_input("Country", value="India", placeholder="United States")
    
    with col2:
        st.header("👤 Personal Details")
        medical_conditions = st.text_area(
            "Medical Conditions (optional)",
            placeholder="e.g., asthma, allergies"
        )
        planned_activity = st.text_area(
            "Planned Activity",
            placeholder="e.g., morning jog for 2 hours"
        )
    
    return UserInput(
        city=city,
        state=state,
        country=country,
        medical_conditions=medical_conditions,
        planned_activity=planned_activity
    )

def main():
    """Main application entry point"""
    initialize_session_state()
    setup_page()
    render_sidebar()
    user_input = render_main_content()
    
    result = None
    
    if st.button("🔍 Analyze & Get Recommendations"):
        if not all([user_input.city, user_input.planned_activity]):
            st.error("Please fill in all required fields (state and medical conditions are optional)")
        elif not all(st.session_state.api_keys.values()):
            st.error("Please provide both API keys in the sidebar")
        else:
            try:
                with st.spinner("🔄 Analyzing conditions..."):
                    result = analyze_conditions(
                        user_input=user_input,
                        api_keys=st.session_state.api_keys
                    )
                    st.success("✅ Analysis completed!")
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

    if result:
        st.markdown("### 📦 Recommendations")
        st.markdown(result)
        
        st.download_button(
            "💾 Download Recommendations",
            data=result,
            file_name=f"aqi_recommendations_{user_input.city}_{user_input.state}.txt",
            mime="text/plain"
        )

if __name__ == "__main__":
    main()