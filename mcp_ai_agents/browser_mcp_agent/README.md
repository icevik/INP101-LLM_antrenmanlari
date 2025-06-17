# 🌐 Tarayıcı MCP Ajanı

![Area](https://github.com/user-attachments/assets/285a6a02-c1a9-4581-b32b-b244f665f648)

Model Context Protocol (MCP) ve Puppeteer entegrasyonlu [MCP-Agent](https://github.com/lastmile-ai/mcp-agent) kullanarak doğal dil komutlarıyla web sitelerini gezmenizi ve etkileşimde bulunmanızı sağlayan bir Streamlit uygulaması.

## Özellikler

- **Doğal Dil Arayüzü**: Basit İngilizce komutlarla tarayıcıyı kontrol edin
- **Tam Tarayıcı Gezinme**: Web sitelerini ziyaret edin ve sayfalar arasında gezinin
- **Etkileşimli Öğeler**: Butonlara tıklayın, formları doldurun ve içeriği kaydırın
- **Görsel Geri Bildirim**: Web sayfası öğelerinin ekran görüntülerini alın
- **Bilgi Çıkarma**: Web sayfalarından içerik çıkarın ve özetleyin
- **Çok Adımlı Görevler**: Konuşma yoluyla karmaşık gezinme dizilerini tamamlayın

## Kurulum

### Gereksinimler

- Python 3.8+
- Node.js ve npm (Puppeteer için)
  - Bu kritik bir gereksinimdir! Uygulama başsız bir tarayıcıyı kontrol etmek için Puppeteer kullanır
  - [nodejs.org](https://nodejs.org/) adresinden indirip kurun
- OpenAI veya Anthropic API Anahtarı

### Kurulum

1. Bu depoyu klonlayın:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd mcp_ai_agents/browser_mcp_agent
   ```

2. Gerekli Python paketlerini yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

3. Node.js ve npm'in kurulu olduğunu doğrulayın:
   ```bash
   node --version
   npm --version
   ```
   Her iki komut da sürüm numaralarını döndürmelidir. Döndürmüyorsa, lütfen Node.js'i kurun.

4. API anahtarlarınızı ayarlayın:
   - OpenAI API Anahtarını bir ortam değişkeni olarak ayarlayın:
     ```bash
     export OPENAI_API_KEY=your-openai-api-key
     ```

### Uygulamayı Çalıştırma

1. Streamlit uygulamasını başlatın:
   ```bash
   streamlit run main.py
   ```

2. Uygulama arayüzünde:
   - Gezinme komutunuzu girin
   - "Komutu Çalıştır"a tıklayın
   - Sonuçları ve ekran görüntülerini görüntüleyin

### Örnek Komutlar

#### Temel Gezinme
- "www.lastmileai.dev adresine git"
- "Önceki sayfaya geri dön"

#### Etkileşim
- "Giriş butonuna tıkla"
- "Daha fazla içerik görmek için aşağı kaydır"

#### İçerik Çıkarma
- "Bu sayfanın ana içeriğini özetle"
- "Gezinme menüsü öğelerini çıkar"
- "Hero bölümünün ekran görüntüsünü al"

#### Çok Adımlı Görevler
- "Bloga git, en son makaleyi bul ve ana noktalarını özetle"

## Mimari

Uygulama şunları kullanır:
- Kullanıcı arayüzü için Streamlit
- LLM'i araçlarla bağlamak için MCP (Model Context Protocol)
- Tarayıcı otomasyonu için Puppeteer
- Ajan Çerçevesi için [MCP-Agent](https://github.com/lastmile-ai/mcp-agent/)
- Komutları yorumlamak ve yanıtlar oluşturmak için OpenAI modelleri
