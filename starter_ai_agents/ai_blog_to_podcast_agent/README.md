## 📰 ➡️ 🎙️ Blog'dan Podcast'e Dönüştürücü
Bu, herhangi bir blog yazısını podcast'e dönüştürmenize olanak sağlayan Streamlit tabanlı bir uygulamadır. Uygulama, özetleme için OpenAI'nin GPT-4 modelini, blog içeriğini çekmek için Firecrawl'ı ve ses oluşturmak için ElevenLabs API'sini kullanır. Kullanıcılar sadece bir blog URL'si girer ve uygulama bloga dayalı bir podcast bölümü oluşturur.

## Özellikler

- **Blog Kazıma**: Firecrawl API kullanarak herhangi bir halka açık blog URL'sinin tam içeriğini çeker.

- **Özet Oluşturma**: OpenAI GPT-4 kullanarak blogun ilgi çekici ve özlü bir özetini oluşturur (2000 karakter içinde).

- **Podcast Oluşturma**: Özeti ElevenLabs ses API'si kullanarak sesli bir podcast'e dönüştürür.

- **API Anahtarı Entegrasyonu**: Çalışması için OpenAI, Firecrawl ve ElevenLabs API anahtarları gerektirir, bunlar yan panel üzerinden güvenli bir şekilde girilir.

## Kurulum

### Gereksinimler 

1. **API Anahtarları**:
    - **OpenAI API Anahtarı**: API anahtarınızı almak için OpenAI'ye kaydolun.

    - **ElevenLabs API Anahtarı**: ElevenLabs'tan ElevenLabs API anahtarınızı alın.

    - **Firecrawl API Anahtarı**: Firecrawl'dan Firecrawl API anahtarınızı alın.

2. **Python 3.8+**: Python 3.8 veya daha yüksek bir sürümün yüklü olduğundan emin olun.

### Kurulum
1. Bu depoyu klonlayın:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps
   cd ai_agent_tutorials/ai_blog_to_podcast_agent
   ```

2. Gerekli Python paketlerini yükleyin:
   ```bash
   pip install -r requirements.txt
   ```
### Uygulamayı Çalıştırma

1. Streamlit uygulamasını başlatın:
   ```bash
   streamlit run blog_to_podcast_agent.py
   ```

2. Uygulama arayüzünde:
    - Yan panelde OpenAI, ElevenLabs ve Firecrawl API anahtarlarınızı girin.

    - Dönüştürmek istediğiniz blog URL'sini girin.

    - "🎙️ Podcast Oluştur" düğmesine tıklayın.

    - Oluşturulan podcast'i dinleyin veya indirin.