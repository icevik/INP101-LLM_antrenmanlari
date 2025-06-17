from typing import Optional, List, Dict, Any, Union
import os
import time
import streamlit as st
from openai import OpenAI
import anthropic
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from enum import Enum
import json
from agno.agent import Agent, RunResponse
from agno.models.anthropic import Claude

# Model Sabitleri
DEEPSEEK_MODEL: str = "deepseek-reasoner"
CLAUDE_MODEL: str = "claude-3-5-sonnet-20241022"

class MimariDesen(str, Enum):
    """Sistem tasarımı için mimari desenler."""
    MIKROSERVISLER = "microservices"  # Küçük, bağımsız servislere ayrılmış
    MONOLITIK = "monolithic"  # Tek, birleşik kod tabanı
    SUNUCUSUZ = "serverless"  # Fonksiyon-olarak-Servis mimarisi
    OLAY_TABANLI = "event_driven"  # Asenkron olay tabanlı iletişim

class VeritabaniTipi(str, Enum):
    """Veritabanı sistemleri türleri."""
    SQL = "sql"  # ACID özellikli ilişkisel veritabanları
    NOSQL = "nosql"  # Esnek şemalar için ilişkisel olmayan veritabanları
    HIBRIT = "hybrid"  # SQL ve NoSQL yaklaşımının birleşimi

class UyumlulukStandardi(str, Enum):
    """Düzenleyici uyumluluk standartları."""
    HIPAA = "hipaa"  # Sağlık verisi koruması
    GDPR = "gdpr"  # AB veri gizliliği düzenlemesi
    SOC2 = "soc2"  # Servis organizasyonu güvenlik kontrolleri
    ISO27001 = "iso27001"  # Bilgi güvenliği yönetimi

class MimariKarar(BaseModel):
    """Mimari kararları ve gerekçelerini temsil eder."""
    desen: MimariDesen
    gerekce: str = Field(..., min_length=50)  # Seçim için detaylı açıklama
    avantaj_dezavantaj: Dict[str, List[str]] = Field(..., alias="trade_offs")  # Artılar ve eksiler
    tahmini_maliyet: Dict[str, float]  # Maliyet dağılımı

class GuvenlikOnlemi(BaseModel):
    """Güvenlik kontrolleri ve uygulama detayları."""
    onlem_tipi: str  # Güvenlik önlemi türü
    uygulama_onceligi: int = Field(..., ge=1, le=5)  # 1-5 öncelik seviyesi
    uyumluluk_standartlari: List[UyumlulukStandardi]  # Uygulanabilir standartlar
    veri_siniflandirma: str  # Veri hassasiyet seviyesi

class AltyapiKaynagi(BaseModel):
    """Altyapı bileşenleri ve özellikleri."""
    kaynak_tipi: str  # Altyapı kaynağı türü
    ozellikler: Dict[str, str]  # Teknik özellikler
    olcek_politikasi: Dict[str, str]  # Ölçeklendirme kuralları ve eşikleri
    tahmini_maliyet: float  # Kaynak başına tahmini maliyet

class TeknikAnaliz(BaseModel):
    """Sistem mimarisinin tam teknik analizi."""
    mimari_karar: MimariKarar  # Temel mimari seçimler
    altyapi_kaynaklari: List[AltyapiKaynagi]  # Gerekli kaynaklar
    guvenlik_onlemleri: List[GuvenlikOnlemi]  # Güvenlik kontrolleri
    veritabani_secimi: VeritabaniTipi  # Veritabanı mimarisi
    uyumluluk_gereksinimleri: List[UyumlulukStandardi] = []  # Gerekli standartlar
    performans_gereksinimleri: List[Dict[str, Union[str, float]]] = []  # Performans metrikleri
    risk_degerlendirmesi: Dict[str, str] = {}  # Belirlenen riskler ve azaltma önlemleri

class ModelZinciri:
    def __init__(self, deepseek_api_key: str, anthropic_api_key: str) -> None:
        self.client = OpenAI(
            api_key=deepseek_api_key,
            base_url="https://api.deepseek.com" 
        )
        self.claude_client = anthropic.Anthropic(api_key=anthropic_api_key)
        
        # Claude modelini sistem komutu ile oluştur
        claude_model = Claude(
            id="claude-3-5-sonnet-20241022", 
            api_key=anthropic_api_key,
            system_prompt="""Kullanıcının sorgusu ve DeepSeek akıl yürütmesi verildiğinde:
            1. Mimari kararların detaylı bir analizini sağlayın
            2. Proje uygulama yol haritası oluşturun
            3. Kapsamlı bir teknik özellik belgesi oluşturun
            4. Çıktıyı uygun bölümlerle temiz markdown formatında düzenleyin
            5. mermaid.js formatında diyagram açıklamaları ekleyin"""
        )
        
        # Yapılandırılmış model ile ajanı başlat
        self.agent = Agent(
            model=claude_model,
            markdown=True
        )
        
        self.deepseek_mesajlari: List[Dict[str, str]] = []
        self.claude_mesajlari: List[Dict[str, Any]] = []
        self.mevcut_model: str = CLAUDE_MODEL

    def get_deepseek_reasoning(self, user_input: str) -> tuple[str, str]:    
        start_time = time.time()

        system_prompt = """Sen bir uzman yazılım mimarı ve teknik danışmansın. Kullanıcının proje gereksinimlerini analiz et 
        ve mimari, araçlar ve uygulama stratejileri hakkında yapılandırılmış akıl yürütme sağla. 

        ÖNEMLİ: Belirli bir mimari desen, veritabanı türü vb. seçme nedenlerinizi kullanıcının anlaması için akıl yürütmenizde belirtin.
        
        ÖNEMLİ: Yanıtınız, aşağıda verilen şemaya uyan geçerli bir JSON nesnesi olmalıdır (string veya başka bir format değil).
        Açıklayıcı metin, markdown biçimlendirmesi veya kod blokları eklemeyin - sadece JSON nesnesini döndürün.
        
        Şema:
        {
            "architecture_decision": {
                "pattern": "one of: microservices|monolithic|serverless|event_driven|layered",
                "rationale": "string",
                "trade_offs": {"advantage": ["list of strings"], "disadvantage": ["list of strings"]},
                "estimated_cost": {"implementation": float, "maintenance": float}
            },
            "infrastructure_resources": [{
                "resource_type": "string",
                "specifications": {"key": "value"},
                "scaling_policy": {"key": "value"},
                "estimated_cost": float
            }],
            "security_measures": [{
                "measure_type": "string",
                "implementation_priority": "integer 1-5",
                "compliance_standards": ["hipaa", "gdpr", "soc2", "hitech", "iso27001", "pci_dss"],
                "estimated_setup_time_days": "integer",
                "data_classification": "one of: protected_health_information|personally_identifiable_information|confidential|public",
                "encryption_requirements": {"key": "value"},
                "access_control_policy": {"role": ["permissions"]},
                "audit_requirements": ["list of strings"]
            }],
            "database_choice": "one of: sql|nosql|graph|time_series|hybrid",
            "ml_capabilities": [{
                "model_type": "string",
                "training_frequency": "string",
                "input_data_types": ["list of strings"],
                "performance_requirements": {"metric": float},
                "hardware_requirements": {"resource": "specification"},
                "regulatory_constraints": ["list of strings"]
            }],
            "data_integrations": [{
                "integration_type": "one of: hl7|fhir|dicom|rest|soap|custom",
                "data_format": "string",
                "frequency": "string",
                "volume": "string",
                "security_requirements": {"key": "value"}
            }],
            "performance_requirements": [{
                "metric_name": "string",
                "target_value": float,
                "measurement_unit": "string",
                "priority": "integer 1-5"
            }],
            "audit_config": {
                "log_retention_period": "integer",
                "audit_events": ["list of strings"],
                "compliance_mapping": {"standard": ["requirements"]}
            },
            "api_config": {
                "version": "string",
                "auth_method": "string",
                "rate_limits": {"role": "requests_per_minute"},
                "documentation_url": "string"
            },
            "error_handling": {
                "retry_policy": {"key": "value"},
                "fallback_strategies": ["list of strings"],
                "notification_channels": ["list of strings"]
            },
            "estimated_team_size": "integer",
            "critical_path_components": ["list of strings"],
            "risk_assessment": {"risk": "mitigation"},
            "maintenance_considerations": ["list of strings"],
            "compliance_requirements": ["list of compliance standards"],
            "data_retention_policy": {"data_type": "retention_period"},
            "disaster_recovery": {"key": "value"},
            "interoperability_standards": ["list of strings"]
        }

        Analizinizde ölçeklenebilirlik, güvenlik, bakım ve teknik borç konularını göz önünde bulundurun.
        Ödünleşimleri göz önünde bulundurarak pratik, modern çözümlere odaklanın."""

        try:
            deepseek_response = self.client.chat.completions.create(
                model="deepseek-reasoner",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_input}
                ],
                max_tokens=3000,
                stream=False   
            )

            reasoning_content = deepseek_response.choices[0].message.reasoning_content
            normal_content = deepseek_response.choices[0].message.content
            
            # Akıl yürütmeyi ayrı göster
            with st.expander("DeepSeek Akıl Yürütme", expanded=True):
                st.markdown(reasoning_content)
            
                
            with st.expander("💭 Teknik Analiz", expanded=True):
                st.markdown(normal_content)
                elapsed_time = time.time() - start_time
                time_str = f"{elapsed_time/60:.1f} dakika" if elapsed_time >= 60 else f"{elapsed_time:.1f} saniye"
                st.caption(f"⏱️ Analiz {time_str} içinde tamamlandı")

                # Hem akıl yürütme hem de normal içeriği döndür
                return reasoning_content, normal_content

        except Exception as e:
            st.error(f"DeepSeek analizinde hata: {str(e)}")
            return "Analiz sırasında hata oluştu", ""
        
    def get_claude_response(self, user_input: str, deepseek_output: tuple[str, str]) -> str:
        try:
            reasoning_content, normal_content = deepseek_output
            
            # Claude'un yanıtı için genişletici oluştur
            with st.expander("🤖 Claude'un Yanıtı", expanded=True):
                response_placeholder = st.empty()
                
                # Kullanıcı girdisi, akıl yürütme ve normal çıktı ile mesajı hazırla
                message = f"""Kullanıcı Sorgusu: {user_input}

                DeepSeek Akıl Yürütme: {reasoning_content}

                DeepSeek Teknik Analiz: {normal_content}
                JSON nesnesindeki her anahtar-değer çifti için kısa ve net bir açıklama verin ve neden seçildiğini açıkça belirtin. Kendi görüşlerinizi kullanmayın, seçimleri açıklamak için akıl yürütme ve yapılandırılmış çıktıyı kullanın."""
                
                # Yanıt almak için Phi Ajanını kullan
                response: RunResponse = self.agent.run(
                    message=message
                )
                
                dub = response.content
                st.markdown(dub)
                return dub

        except Exception as e:
            st.error(f"Claude yanıtında hata: {str(e)}")
            return "Yanıt alınırken hata oluştu"

def main() -> None:
    """Streamlit uygulamasını çalıştırmak için ana fonksiyon."""
    st.title("🤖 R1 ile AI Sistem Mimarı Danışmanı")

    # İpucu rehberi ekle
    st.info("""
    📝 En iyi sonuçlar için, sorgunuzu şu şekilde yapılandırın:
    
    1. **Proje Bağlamı**: Projenizin/sisteminizin kısa açıklaması
    2. **Gereksinimler**: Temel işlevsel ve işlevsel olmayan gereksinimler
    3. **Kısıtlamalar**: Teknik, bütçe veya zaman kısıtlamaları
    4. **Ölçek**: Beklenen kullanıcı tabanı ve büyüme projeksiyonları
    5. **Güvenlik/Uyumluluk**: Özel güvenlik veya düzenleyici ihtiyaçlar
    
    Örnek:
    ```
    Şunları yapabilen bir sağlık veri yönetim sistemi oluşturmam gerekiyor:
    - Hasta kayıtlarını ve randevuları yönetir
    - 10.000 kullanıcıya ölçeklenebilir
    - HIPAA uyumlu olmalı
    - İlk kurulum için 50.000$ bütçe kısıtlaması
    - Mevcut hastane sistemleriyle entegre olmalı
    ```
    """)

    # API anahtarları için kenar çubuğu
    with st.sidebar:
        st.header("⚙️ Yapılandırma")
        deepseek_api_key = st.text_input("DeepSeek API Anahtarı", type="password")
        anthropic_api_key = st.text_input("Anthropic API Anahtarı", type="password")
        
        if st.button("🗑️ Sohbet Geçmişini Temizle"):
            st.session_state.messages = []
            st.rerun()

    # Mesajlar için oturum durumunu başlat
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Sohbet mesajlarını göster
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Sohbet girişi
    if prompt := st.chat_input("Ne öğrenmek istersiniz?"):
        if not deepseek_api_key or not anthropic_api_key:
            st.error("⚠️ Lütfen kenar çubuğuna her iki API anahtarını da girin.")
            return

        # ModelZinciri'ni başlat
        chain = ModelZinciri(deepseek_api_key, anthropic_api_key)

        # Kullanıcı mesajını sohbete ekle
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # AI yanıtını al
        with st.chat_message("assistant"):
            with st.spinner("🤔 Düşünüyor..."):
                deepseek_output = chain.get_deepseek_reasoning(prompt)
            
            
            with st.spinner("✍️ Yanıt Veriyor..."):
                response = chain.get_claude_response(prompt, deepseek_output)
                st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()