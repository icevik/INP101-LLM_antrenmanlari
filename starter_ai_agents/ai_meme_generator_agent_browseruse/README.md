# 🥸 AI Meme Oluşturucu Ajan - Tarayıcı Kullanımı

AI Meme Oluşturucu Ajan, yapay zeka ajanları kullanarak meme oluşturan güçlü bir tarayıcı otomasyon aracıdır. Bu uygulama, çoklu LLM yeteneklerini otomatik tarayıcı etkileşimleriyle birleştirerek, doğrudan web sitesi manipülasyonu yoluyla metin komutlarına dayalı memeler oluşturur.

## Özellikler

- **Çoklu LLM Desteği**
  - Claude 3.5 Sonnet (Anthropic)
  - GPT-4o (OpenAI)
  - Deepseek v3 (Deepseek)
  - API anahtarı doğrulaması ile otomatik model değiştirme

- **Tarayıcı Otomasyonu**:
  - imgflip.com meme şablonlarıyla doğrudan etkileşim
  - İlgili meme formatları için otomatik arama
  - Üst/alt yazılar için dinamik metin ekleme
  - Oluşturulan memelerden görsel bağlantı çıkarma

- **Akıllı Oluşturma İş Akışı**:
  - Komutlardan eylem fiili çıkarma
  - Metaforik şablon eşleştirme
  - Çok adımlı kalite doğrulama
  - Başarısız oluşturmalar için otomatik yeniden deneme mekanizması

- **Kullanıcı Dostu Arayüz**:
  - Model yapılandırma kenar çubuğu
  - API anahtarı yönetimi
  - Tıklanabilir bağlantılarla doğrudan meme önizleme
  - Duyarlı hata işleme

Gerekli API anahtarları:
- **Anthropic** (Claude için)
- **Deepseek**
- **OpenAI** (GPT-4o için)

## Nasıl Çalıştırılır

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd ai_agent_tutorials/ai_meme_generator_browseruse
   ```
2. **Bağımlılıkları yükleyin**:
    ```bash
    pip install -r requirements.txt
    ```
3. **Streamlit uygulamasını çalıştırın**:
    ```bash
    streamlit run ai_meme_generator.py
    ```