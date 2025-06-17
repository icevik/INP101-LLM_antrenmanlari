# 🎙️ Müşteri Destek Sesli Asistanı

OpenAI SDK destekli, bilgi tabanınız hakkındaki sorulara OpenAI'nin GPT-4 ve TTS yeteneklerini kullanarak sesli yanıtlar veren bir müşteri destek asistanı uygulaması. Sistem, Firecrawl ile dokümantasyon web sitelerini tarar, içeriği Qdrant ile aranabilir bir bilgi tabanına işler ve kullanıcı sorgularına hem metin hem de sesli yanıtlar sağlar.

## Özellikler

- Bilgi Tablosu Oluşturma

  - Firecrawl kullanarak dokümantasyon web sitelerini tarar
  - İçeriği Qdrant vektör veritabanında saklar ve indeksler
  - FastEmbed kullanarak anlamsal arama yetenekleri için gömme oluşturur
- **Yapay Zeka Asistan Ekibi**
  - **Dokümantasyon İşleyici**: Dokümantasyon içeriğini analiz eder ve kullanıcı sorgularına net, özlü yanıtlar üretir
  - **TTS Asistanı**: Metin yanıtlarını uygun hız ve vurgu ile doğal sesli konuşmaya dönüştürür
  - **Ses Özelleştirme**: Birden fazla OpenAI TTS sesini destekler:
    - alloy, ash, ballad, coral, echo, fable, onyx, nova, sage, shimmer, verse

- **Etkileşimli Arayüz**
  - Kenar çubuğu yapılandırması ile temiz Streamlit arayüzü
  - Gerçek zamanlı dokümantasyon araması ve yanıt üretimi
  - İndirme özelliği ile yerleşik ses oynatıcı
  - Sistem başlatma ve sorgu işleme için ilerleme göstergeleri

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/ai_agent_tutorials/ai_voice_agent_openaisdk
   
   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

2. **API Anahtarlarını Yapılandırın**
   - OpenAI API anahtarını [OpenAI Platform](https://platform.openai.com)'dan alın
   - Qdrant API anahtarı ve URL'sini [Qdrant Cloud](https://cloud.qdrant.io)'dan alın
   - Dokümantasyon taraması için Firecrawl API anahtarını alın

3. **Uygulamayı Çalıştırın**
   ```bash
   streamlit run ai_voice_agent_docs.py
   ```

4. **Arayüzü Kullanın**
   - Kenar çubuğuna API kimlik bilgilerini girin
   - Hakkında bilgi almak istediğiniz dokümantasyon URL'sini girin
   - Açılır menüden tercih ettiğiniz sesi seçin
   - Dokümantasyonu işlemek için "Sistemi Başlat"a tıklayın
   - Sorular sorun ve hem metin hem de sesli yanıtlar alın

## Detaylı Özellikler

- **Bilgi Tablosu Oluşturma**
  - Dokümantasyonunuzdan aranabilir bir bilgi tabanı oluşturur
  - Belge yapısını ve meta verileri korur
  - Çoklu sayfa taramasını destekler (varsayılan yapılandırmada sayfa başına 5 sayfa ile sınırlıdır)

- **Vektör Arama**
  - Gömme oluşturmak için FastEmbed kullanır
  - İlgili içeriği bulmak için anlamsal arama yetenekleri
  - Qdrant kullanarak verimli belge alımı

- **Ses Üretimi**
  - OpenAI'nin TTS modellerini kullanarak yüksek kaliteli metin-ses dönüşümü
  - Özelleştirme için birden fazla ses seçeneği
  - Uygun hız ve vurgu ile doğal konuşma kalıpları
