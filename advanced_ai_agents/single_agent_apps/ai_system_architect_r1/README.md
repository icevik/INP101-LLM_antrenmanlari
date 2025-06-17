# 🤖 R1 ile AI Sistem Mimarı Danışmanı

DeepSeek R1'in Akıl Yürütme ve Claude'un birleşimini kullanan çift model yaklaşımıyla uzman yazılım mimarisi analizi ve önerileri sunan bir Agno agentik sistemi. Sistem, karmaşık yazılım sistemleri için detaylı teknik analiz, uygulama yol haritaları ve mimari kararlar sağlar.

## Özellikler

- **Çift AI Model Mimarisi**
  - **DeepSeek Akıl Yürütücü**: Mimari desenler, araçlar ve uygulama stratejileri hakkında başlangıç teknik analizi ve yapılandırılmış akıl yürütme sağlar
  - **Claude-3.5**: DeepSeek'in analizine dayanarak detaylı açıklamalar, uygulama yol haritaları ve teknik özellikler oluşturur

- **Kapsamlı Analiz Bileşenleri**
  - Mimari Desen Seçimi
  - Altyapı Kaynak Planlaması
  - Güvenlik Önlemleri ve Uyumluluk
  - Veritabanı Mimarisi
  - Performans Gereksinimleri
  - Maliyet Tahmini
  - Risk Değerlendirmesi

- **Analiz Türleri**
  - Gerçek Zamanlı Olay İşleme Sistemleri
  - Sağlık Veri Platformları
  - Finansal Ticaret Platformları
  - Çok Kiracılı SaaS Çözümleri
  - Dijital İçerik Dağıtım Ağları
  - Tedarik Zinciri Yönetim Sistemleri

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_system_architect_r1
   
   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

2. **API Anahtarlarını Yapılandırın**
   - DeepSeek API anahtarını DeepSeek platformundan alın
   - Anthropic API anahtarını [Anthropic Platform](https://www.anthropic.com)'dan alın

3. **Uygulamayı Çalıştırın**
   ```bash
   streamlit run ai_system_architect_r1.py
   ```

4. **Arayüzü Kullanın**
   - Kenar çubuğunda API kimlik bilgilerini girin
   - İsteğinizi şunlarla yapılandırın:
     - Proje Bağlamı
     - Gereksinimler
     - Kısıtlamalar
     - Ölçek
     - Güvenlik/Uyumluluk ihtiyaçları
   - Detaylı analiz sonuçlarını görüntüleyin

## Örnek Test İstekleri:

### 1. Finansal Ticaret Platformu
"Piyasa veri akışlarını işleyen, milisaniyenin altında gecikme süresiyle işlemleri gerçekleştiren, denetim izlerini koruyan ve karmaşık risk hesaplamalarını yapan yüksek frekanslı bir ticaret platformu oluşturmamız gerekiyor. Sistem global olarak dağıtılmış olmalı, saniyede 100.000 işlemi işleyebilmeli ve sağlam felaket kurtarma yeteneklerine sahip olmalı."

### 2. Çok Kiracılı SaaS Platformu
"Kiracı başına özelleştirmeyi destekleyen, farklı veri yerleşim gereksinimlerini karşılayan, çevrimdışı yetenekleri destekleyen ve kiracılar arasında performans izolasyonunu koruyan bir kurumsal kaynak planlama için çok kiracılı SaaS platformu tasarlayın. Sistem 10.000 eşzamanlı kullanıcıya ölçeklenebilmeli ve özel entegrasyonları desteklemelidir."

## Notlar

- Hem DeepSeek hem de Anthropic API anahtarları gerektirir
- Detaylı açıklamalarla gerçek zamanlı analiz sağlar
- Sohbet tabanlı etkileşimi destekler
- Tüm mimari kararlar için net akıl yürütme içerir
- API kullanım maliyetleri uygulanır


