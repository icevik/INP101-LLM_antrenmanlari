from typing import Dict, Optional
from dataclasses import dataclass
from pydantic import BaseModel, Field
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from firecrawl import FirecrawlApp
import gradio as gr
import json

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
        """Konuma göre URL formatla, eyalet olan ve olmayan durumları ele al"""
        country_clean = country.lower().replace(' ', '-')
        city_clean = city.lower().replace(' ', '-')
        
        if not state or state.lower() == 'none':
            return f"https://www.aqi.in/dashboard/{country_clean}/{city_clean}"
        
        state_clean = state.lower().replace(' ', '-')
        return f"https://www.aqi.in/dashboard/{country_clean}/{state_clean}/{city_clean}"
    
    def fetch_aqi_data(self, city: str, state: str, country: str) -> tuple[Dict[str, float], str]:
        """Firecrawl kullanarak AQI verilerini getir"""
        try:
            url = self._format_url(country, state, city)
            info_msg = f"URL'ye erişiliyor: {url}"
            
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
            
            return aqi_response.data, info_msg
            
        except Exception as e:
            error_msg = f"AQI verisi alınırken hata oluştu: {str(e)}"
            return {
                'aqi': 0,
                'temperature': 0,
                'humidity': 0,
                'wind_speed': 0,
                'pm25': 0,
                'pm10': 0,
                'co': 0
            }, error_msg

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
    city: str,
    state: str,
    country: str,
    medical_conditions: str,
    planned_activity: str,
    firecrawl_key: str,
    openai_key: str
) -> tuple[str, str, str, str]:
    """Koşulları analiz et ve AQI verilerini, önerileri ve durum mesajlarını döndür"""
    try:
        # Analizörleri başlat
        aqi_analyzer = AQIAnalyzer(firecrawl_key=firecrawl_key)
        health_agent = HealthRecommendationAgent(openai_key=openai_key)
        
        # Kullanıcı girişini oluştur
        user_input = UserInput(
            city=city,
            state=state,
            country=country,
            medical_conditions=medical_conditions,
            planned_activity=planned_activity
        )
        
        # AQI verilerini al
        aqi_data, info_msg = aqi_analyzer.fetch_aqi_data(
            city=user_input.city,
            state=user_input.state,
            country=user_input.country
        )
        
        # AQI verilerini görüntüleme için formatla
        aqi_json = json.dumps({
            "Hava Kalitesi İndeksi (AQI)": aqi_data['aqi'],
            "PM2.5": f"{aqi_data['pm25']} µg/m³",
            "PM10": f"{aqi_data['pm10']} µg/m³",
            "Karbon Monoksit (CO)": f"{aqi_data['co']} ppb",
            "Sıcaklık": f"{aqi_data['temperature']}°C",
            "Nem": f"{aqi_data['humidity']}%",
            "Rüzgar Hızı": f"{aqi_data['wind_speed']} km/saat"
        }, indent=2)
        
        # Önerileri al
        recommendations = health_agent.get_recommendations(aqi_data, user_input)
        
        warning_msg = """
        ⚠️ Not: Gösterilen veriler web sitesindeki gerçek zamanlı değerlerle eşleşmeyebilir. 
        Bunun nedenleri:
        - Firecrawl'da önbelleğe alınmış veriler
        - Hız sınırlaması
        - Web sitesi güncellemelerinin yakalanmaması
        
        Gerçek zamanlı değerler için sayfayı yenilemeyi veya web sitesini doğrudan kontrol etmeyi düşünün.
        """
        
        return aqi_json, recommendations, info_msg, warning_msg
        
    except Exception as e:
        error_msg = f"Hata oluştu: {str(e)}"
        return "", "Analiz başarısız", error_msg, ""

def create_demo() -> gr.Blocks:
    """Gradio arayüzünü oluştur ve yapılandır"""
    with gr.Blocks(title="AQI Analiz Ajanı") as demo:
        gr.Markdown(
            """
            # 🌍 AQI Analiz Ajanı
            Hava kalitesi koşullarına göre kişiselleştirilmiş sağlık önerileri alın.
            """
        )
        
        # API Yapılandırması
        with gr.Accordion("API Yapılandırması", open=False):
            firecrawl_key = gr.Textbox(
                label="Firecrawl API Anahtarı",
                type="password",
                placeholder="Firecrawl API anahtarınızı girin"
            )
            openai_key = gr.Textbox(
                label="OpenAI API Anahtarı",
                type="password",
                placeholder="OpenAI API anahtarınızı girin"
            )
        
        # Konum Detayları
        with gr.Row():
            with gr.Column():
                city = gr.Textbox(label="Şehir", placeholder="örn., İstanbul")
                state = gr.Textbox(
                    label="Eyalet",
                    placeholder="Birlik Bölgeleri veya ABD şehirleri için boş bırakın",
                    value=""
                )
                country = gr.Textbox(label="Ülke", value="Türkiye")
        
        # Kişisel Detaylar
        with gr.Row():
            with gr.Column():
                medical_conditions = gr.Textbox(
                    label="Sağlık Durumu (isteğe bağlı)",
                    placeholder="örn., astım, alerjiler",
                    lines=2
                )
                planned_activity = gr.Textbox(
                    label="Planlanan Aktivite",
                    placeholder="örn., 2 saatlik sabah yürüyüşü",
                    lines=2
                )
        
        # Durum Mesajları
        info_box = gr.Textbox(label="ℹ️ Durum", interactive=False)
        warning_box = gr.Textbox(label="⚠️ Uyarı", interactive=False)
        
        # Çıktı Alanları
        aqi_data_json = gr.JSON(label="📊 Mevcut Hava Kalitesi Verileri")
        recommendations = gr.Markdown(label="🏥 Sağlık Önerileri")
        
        # Analiz Butonu
        analyze_btn = gr.Button("🔍 Analiz Et ve Önerileri Al", variant="primary")
        analyze_btn.click(
            fn=analyze_conditions,
            inputs=[
                city,
                state,
                country,
                medical_conditions,
                planned_activity,
                firecrawl_key,
                openai_key
            ],
            outputs=[aqi_data_json, recommendations, info_box, warning_box]
        )
        
        # Örnekler
        gr.Examples(
            examples=[
                ["İstanbul", "", "Türkiye", "astım", "30 dakikalık sabah yürüyüşü"],
                ["Ankara", "", "Türkiye", "", "açık hava yoga seansı"],
                ["İzmir", "", "Türkiye", "alerjiler", "öğleden sonra koşu"],
                ["Bursa", "", "Türkiye", "yok", "2 saatlik tenis"]
            ],
            inputs=[city, state, country, medical_conditions, planned_activity]
        )
    
    return demo

if __name__ == "__main__":
    demo = create_demo()
    demo.launch(share=True)
