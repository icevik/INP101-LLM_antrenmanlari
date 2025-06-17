# AI Hizmetler Ajansı 👨‍💼

Yazılım projelerini analiz etmek ve planlamak için birden fazla yapay zeka ajanı kullanan tam kapsamlı bir dijital ajans simülasyonu yapan yapay zeka uygulaması. Her ajan, stratejik planlamadan teknik uygulamaya kadar proje yaşam döngüsünde farklı bir rolü temsil eder.

## Demo: 

https://github.com/user-attachments/assets/a0befa3a-f4c3-400d-9790-4b9e37254405

## Özellikler

### Beş özel yapay zeka ajanı 

- **CEO Ajanı**: Stratejik lider ve son karar verici
  - Yapılandırılmış değerlendirme kullanarak girişim fikirlerini analiz eder
  - Ürün, teknik, pazarlama ve finansal alanlarda stratejik kararlar alır
  - AnalyzeStartupTool ve MakeStrategicDecision araçlarını kullanır

- **CTO Ajanı**: Teknik mimari ve uygulanabilirlik uzmanı
  - Teknik gereksinimleri ve uygulanabilirliği değerlendirir
  - Mimari kararlar sağlar
  - QueryTechnicalRequirements ve EvaluateTechnicalFeasibility araçlarını kullanır

- **Ürün Yöneticisi Ajanı**: Ürün stratejisi uzmanı
  - Ürün stratejisi ve yol haritasını belirler
  - Teknik ve pazarlama ekipleri arasında koordinasyon sağlar
  - Ürün-pazar uyumuna odaklanır

- **Geliştirici Ajanı**: Teknik uygulama uzmanı
  - Detaylı teknik uygulama rehberliği sağlar
  - Optimal teknoloji yığını ve bulut çözümleri önerir
  - Geliştirme maliyetlerini ve zaman çizelgelerini tahmin eder

- **Müşteri Başarı Ajanı**: Pazarlama stratejisi lideri
  - Piyasaya giriş stratejileri geliştirir
  - Müşteri edinme yaklaşımlarını planlar
  - Ürün ekibiyle koordinasyon sağlar

### Özel Araçlar

Ajans, yapılandırılmış analiz için OpenAI Şeması ile oluşturulmuş özel araçlar kullanır:
- **Analiz Araçları**: Pazar değerlendirmesi ve girişim fikri analizi için AnalyzeProjectRequirements
- **Teknik Araçlar**: Teknik değerlendirme için CreateTechnicalSpecification

### 🔄 Asenkron İletişim

Ajans asenkron modda çalışır, bu sayede:
- Farklı ajanlardan gelen analizlerin paralel işlenmesi
- Verimli çoklu ajan işbirliği
- Ajanlar arası gerçek zamanlı iletişim
- Daha iyi performans için engellemeyen işlemler

### 🔗 Ajan İletişim Akışları
- CEO ↔️ Tüm Ajanlar (Stratejik Denetim)
- CTO ↔️ Geliştirici (Teknik Uygulama)
- Ürün Yöneticisi ↔️ Pazarlama Yöneticisi (Piyasaya Giriş Stratejisi)
- Ürün Yöneticisi ↔️ Geliştirici (Özellik Uygulaması)
- (ve daha fazlası!)

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için aşağıdaki adımları izleyin:
Her şeyden önce, OpenAI API Anahtarınızı buradan alın: https://platform.openai.com/api-keys

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_services_agency
   ```

2. **Bağımlılıkları yükleyin**:
    ```bash
    pip install -r requirements.txt
    ```

3. **Streamlit uygulamasını çalıştırın**:
    ```bash
    streamlit run ai_services_agency/agency.py
    ```

4. **OpenAI API Anahtarınızı** yan menüde istenildiğinde girin ve girişim fikrinizi analiz etmeye başlayın!
