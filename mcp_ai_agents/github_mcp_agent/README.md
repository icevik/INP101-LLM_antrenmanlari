# 🐙 GitHub MCP Ajanı

Model Context Protocol (MCP) aracılığıyla doğal dil sorguları kullanarak GitHub depolarını keşfetmenizi ve analiz etmenizi sağlayan bir Streamlit uygulaması.

## Özellikler

- **Doğal Dil Arayüzü**: Depolar hakkında düz İngilizce ile sorular sorun
- **Kapsamlı Analiz**: Sorunları, pull request'leri, depo aktivitesini ve kod istatistiklerini keşfedin
- **Etkileşimli Arayüz**: Örnek sorgular ve özel giriş ile kullanıcı dostu arayüz
- **MCP Entegrasyonu**: GitHub API'si ile etkileşim için Model Context Protocol'ü kullanır
- **Gerçek Zamanlı Sonuçlar**: Depo aktivitesi ve sağlığı hakkında anında içgörüler elde edin

## Kurulum

### Gereksinimler

- Python 3.8+
- Node.js ve npm (MCP GitHub sunucusu için)
  - Bu kritik bir gereksinimdir! Uygulama MCP GitHub sunucusunu çalıştırmak için `npx` kullanır
  - [nodejs.org](https://nodejs.org/) adresinden indirip kurun
- Uygun izinlere sahip GitHub Kişisel Erişim Tokeni
- OpenAI API Anahtarı

### Kurulum

1. Bu depoyu klonlayın:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd mcp-github-agent
   ```

2. Gerekli Python paketlerini yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

3. Node.js ve npm'in kurulu olduğunu doğrulayın:
   ```bash
   node --version
   npm --version
   npx --version
   ```
   Bu komutların tümü sürüm numaraları döndürmelidir. Dönmüyorsa, lütfen Node.js'i kurun.

4. API anahtarlarınızı ayarlayın:
   - OpenAI API Anahtarını bir ortam değişkeni olarak ayarlayın:
     ```bash
     export OPENAI_API_KEY=your-openai-api-key
     ```
   - GitHub tokeni doğrudan uygulama arayüzünde girilecektir

5. GitHub Kişisel Erişim Tokeni oluşturun:
   - https://github.com/settings/tokens adresini ziyaret edin
   - `repo` ve `user` kapsamlarına sahip yeni bir token oluşturun
   - Tokeni güvenli bir yerde saklayın

### Uygulamayı Çalıştırma

1. Streamlit uygulamasını başlatın:
   ```bash
   streamlit run app.py
   ```

2. Uygulama arayüzünde:
   - Yan çubukta GitHub tokeninizi girin
   - Analiz edilecek bir depo belirtin
   - Bir sorgu türü seçin veya kendiniz yazın
   - "Sorguyu Çalıştır"a tıklayın

### Örnek Sorgular

#### Sorunlar
- "Etiketlere göre sorunları göster"
- "Hangi sorunlar aktif olarak tartışılıyor?"
- "Hata olarak etiketlenmiş sorunları bul"

#### Pull Request'ler
- "Hangi PR'ların incelemeye ihtiyacı var?"
- "Son birleştirilen PR'ları göster"
- "Çakışmalı PR'ları bul"

#### Depo
- "Depo sağlık metriklerini göster"
- "Depo aktivite desenlerini göster"
- "Kod kalitesi trendlerini analiz et"
