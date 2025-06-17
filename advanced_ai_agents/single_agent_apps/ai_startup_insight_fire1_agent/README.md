# 🔥 Firecrawl FIRE-1 Ajanı ile AI Startup İçgörüsü

Firecrawl'in FIRE-1 ajanı + extract v1 endpoint'i ve Agno Agent framework'ü kullanılarak geliştirilmiş, yeni bir startup hakkında anında detaylı bilgi edinmenizi sağlayan gelişmiş web çıkarma ve analiz aracı! Bu uygulama, startup web sitelerinden yapılandırılmış verileri otomatik olarak çıkarır ve AI destekli iş analizi sunar, böylece şirketler hakkında manuel araştırma yapmadan bilgi toplamayı kolaylaştırır.

## Özellikler

- 🌐 **Akıllı Web Çıkarma**:

  - Herhangi bir şirket web sitesinden yapılandırılmış veri çıkarma
  - Şirket bilgilerini, misyonunu ve ürün özelliklerini otomatik olarak tanımlama
  - Birden fazla web sitesini sırayla işleme
- 🔍 **Gelişmiş Web Gezinme**:

  - Butonlar, bağlantılar ve dinamik öğelerle etkileşim
  - Sayfalama ve çok adımlı süreçleri yönetme
  - Birden fazla sayfadaki bilgilere erişim
- 🧠 **AI İş Analizi**:

  - Çıkarılan şirket verilerinin içgörülü özetlerini oluşturma
  - Benzersiz değer önerilerini ve pazar fırsatlarını belirleme
  - Uygulanabilir iş zekası sağlama
- 📊 **Yapılandırılmış Veri Çıktısı**:

  - Bilgileri tutarlı bir JSON şemasında düzenleme
  - Şirket adı, açıklama, misyon ve ürün özelliklerini çıkarma
  - Daha fazla işlem için çıktıyı standartlaştırma
- 🎯 **Etkileşimli Arayüz**:

  - Kullanıcı dostu Streamlit arayüzü
  - Birden fazla URL'yi paralel olarak işleme
  - Çıkarılan verilerin ve analizin net sunumu

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**

   ```bash
   # Depoyu klonlayın

   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_startup_insight_fire1_agent
   ```

   # Bağımlılıkları yükleyin


   ```
   pip install -r requirements.txt

   ```
2. **API Anahtarlarını Yapılandırın**

   - [Firecrawl](https://firecrawl.dev) adresinden Firecrawl API anahtarı alın
   - [OpenAI Platform](https://platform.openai.com) adresinden OpenAI API anahtarı alın
3. **Uygulamayı Çalıştırın**

   ```bash
   streamlit run ai_startup_insight_fire1_agent.py
   ```

## Kullanım

1. Yukarıdaki komutu kullanarak uygulamayı başlatın
2. Kenar çubuğunda Firecrawl ve OpenAI API anahtarlarınızı girin
3. Metin alanına bir veya daha fazla şirket web sitesi URL'si girin (her satıra bir tane)
4. Çıkarma ve analiz sürecini başlatmak için "🚀 Analizi Başlat" düğmesine tıklayın
5. Sekmeli arayüzde her web sitesi için yapılandırılmış verileri ve AI analizini görüntüleyin

## Denenecek Örnek Web Siteleri

- https://www.spurtest.com
- https://cluely.com
- https://www.harvey.ai

## Kullanılan Teknolojiler

- **Firecrawl FIRE-1**: Gelişmiş web çıkarma ajanı
- **Agno Agent Framework**: AI analiz yetenekleri için
- **OpenAI GPT Modelleri**: İş içgörüsü oluşturma için
- **Streamlit**: Etkileşimli web arayüzü için

## Gereksinimler

- Python 3.8+
- Firecrawl API anahtarı
- OpenAI API anahtarı
- Web çıkarma için internet bağlantısı
