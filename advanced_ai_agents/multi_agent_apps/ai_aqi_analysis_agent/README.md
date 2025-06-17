# 🌍 AQI Analiz Ajanı

AQI Analiz Ajanı, Firecrawl ve Agno'nun AI Ajan çerçevesi ile desteklenen güçlü bir hava kalitesi izleme ve sağlık önerileri aracıdır. Bu uygulama, gerçek zamanlı hava kalitesi verilerini analiz ederek ve kişiselleştirilmiş sağlık önerileri sunarak kullanıcıların açık hava aktiviteleri hakkında bilinçli kararlar almasına yardımcı olur.

## Özellikler

- **Çoklu Ajan Sistemi**
    - **AQI Analizcisi**: Gerçek zamanlı hava kalitesi verilerini çeker ve işler
    - **Sağlık Öneri Ajanı**: Kişiselleştirilmiş sağlık tavsiyeleri oluşturur

- **Hava Kalitesi Metrikleri**:
  - Genel Hava Kalitesi İndeksi (AQI)
  - Partikül Madde (PM2.5 ve PM10)
  - Karbon Monoksit (CO) seviyeleri
  - Sıcaklık
  - Nem
  - Rüzgar Hızı

- **Kapsamlı Analiz**:
  - Gerçek zamanlı veri görselleştirme
  - Sağlık etki değerlendirmesi
  - Aktivite güvenlik önerileri
  - Açık hava aktiviteleri için en iyi zaman önerileri
  - Hava durumu koşulları korelasyonları

- **Etkileşimli Özellikler**:
  - Konum tabanlı analiz
  - Tıbbi durum değerlendirmeleri
  - Aktiviteye özel öneriler
  - İndirilebilir raporlar
  - Hızlı test için örnek sorgular

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için şu adımları izleyin:

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd ai_agent_tutorials/ai_aqi_analysis_agent
   ```

2. **Bağımlılıkları yükleyin**:
    ```bash
    pip install -r requirements.txt
    ```

3. **API anahtarlarınızı ayarlayın**:
    - OpenAI API anahtarı alın: https://platform.openai.com/api-keys
    - Firecrawl API anahtarı alın: [Firecrawl websitesi](https://www.firecrawl.dev/app/api-keys)

4. **Gradio uygulamasını çalıştırın**:
    ```bash
    python ai_aqi_analysis_agent.py
    ```

5. **Web Arayüzüne Erişin**:
    - Terminal iki URL gösterecektir:
      - Yerel URL: `http://127.0.0.1:7860` (yerel erişim için)
      - Genel URL: `https://xxx-xxx-xxx.gradio.live` (geçici genel erişim için)
    - Web arayüzünü tarayıcınızda açmak için URL'lerden birine tıklayın

## Kullanım

1. API Yapılandırma bölümünde API anahtarlarınızı girin
2. Konum bilgilerini girin:
   - Şehir adı
   - Eyalet (Birleşik Bölgeler/ABD şehirleri için isteğe bağlı)
   - Ülke
3. Kişisel bilgileri sağlayın:
   - Tıbbi durumlar (isteğe bağlı)
   - Planlanan açık hava aktivitesi
4. "Analiz Et ve Önerileri Al" düğmesine tıklayarak şunları alın:
   - Mevcut hava kalitesi verileri
   - Sağlık etki analizi
   - Aktivite güvenlik önerileri
5. Hızlı test için örnek sorguları deneyin

## Not

Hava kalitesi verileri Firecrawl'ın web kazıma yetenekleri kullanılarak çekilir. Önbelleğe alma ve hız sınırlaması nedeniyle, veriler her zaman web sitesindeki gerçek zamanlı değerlerle eşleşmeyebilir. En doğru gerçek zamanlı veriler için, kaynak web sitesini doğrudan kontrol etmeniz önerilir.
