# Google ADK ile AI Finansal Koç Ajanı 💰

**AI Finansal Koç**, Google'ın ADK (Agent Development Kit) çerçevesi ile desteklenen kişiselleştirilmiş bir finansal danışmandır. Bu uygulama, kullanıcıların gelir, gider, borç ve finansal hedeflerini içeren girdilerine dayanarak kapsamlı finansal analiz ve öneriler sunar.

## Özellikler

- **Çoklu Ajanlı Finansal Analiz Sistemi**
    - Bütçe Analiz Ajanı: Harcama kalıplarını analiz eder ve optimizasyon önerileri sunar
    - Tasarruf Stratejisi Ajanı: Kişiselleştirilmiş tasarruf planları ve acil durum fonu stratejileri oluşturur
    - Borç Azaltma Ajanı: Avalanche ve snowball yöntemlerini kullanarak optimize edilmiş borç ödeme stratejileri geliştirir

- **Gider Analizi**:
  - CSV yükleme ve manuel gider girişi desteği
  - Tarih, kategori ve tutar takibi ile CSV işlem analizi
  - Kategoriye göre harcama dağılımının görsel analizi
  - Otomatik gider kategorilendirme ve kalıp tespiti

- **Tasarruf Önerileri**:
  - Acil durum fonu boyutlandırma ve oluşturma stratejileri
  - Farklı hedefler için özel tasarruf tahsisleri
  - Tutarlı tasarruf için pratik otomasyon teknikleri
  - İlerleme takibi ve kilometre taşı önerileri

- **Borç Yönetimi**:
  - Faiz oranı optimizasyonu ile çoklu borç yönetimi
  - Avalanche ve snowball yöntemleri arasında karşılaştırma
  - Görsel borç ödeme zaman çizelgesi ve faiz tasarrufu analizi
  - Uygulanabilir borç azaltma önerileri

- **İnteraktif Görselleştirmeler**:
  - Gider dağılımı için pasta grafikleri
  - Gelir ve gider karşılaştırması için çubuk grafikleri
  - Borç karşılaştırma grafikleri
  - İlerleme takip metrikleri

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için aşağıdaki adımları izleyin:

1. **API Anahtarı Alın**:
   - Google AI Studio'dan ücretsiz bir Gemini API Anahtarı alın: https://aistudio.google.com/apikey
   - Proje kök dizininde bir `.env` dosyası oluşturun ve API anahtarınızı ekleyin:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```

2. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/ai_agent_tutorials/ai_financial_coach_agent
   ```

3. **Bağımlılıkları Yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Streamlit Uygulamasını Çalıştırın**:
   ```bash
   streamlit run ai_financial_coach_agent.py
   ```

## CSV Dosya Formatı

Uygulama aşağıdaki gerekli sütunlara sahip CSV dosyalarını kabul eder:
- `Date`: YYYY-MM-DD formatında işlem tarihi
- `Category`: Gider kategorisi
- `Amount`: İşlem tutarı (para birimi sembolleri ve virgül formatlaması desteklenir)

Örnek:
```csv
Date,Category,Amount
2024-01-01,Housing,1200.00
2024-01-02,Food,150.50
2024-01-03,Transportation,45.00
```

Bir şablon CSV dosyası, uygulamanın kenar çubuğundan doğrudan indirilebilir.
