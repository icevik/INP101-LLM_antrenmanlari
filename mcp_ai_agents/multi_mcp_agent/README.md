# 🚀 Çoklu-MCP Akıllı Asistan

Çoklu-MCP Akıllı Asistan, doğal dil etkileşimleri aracılığıyla GitHub, Perplexity, Takvim ve Gmail hizmetlerine sorunsuz erişim sağlayan, birden fazla Model Bağlam Protokolü (MCP) sunucusunu entegre eden güçlü bir üretkenlik aracıdır. Bu gelişmiş yapay zeka asistanı, Agno'nun Yapay Zeka Ajan çerçevesi tarafından desteklenmekte ve dijital çalışma alanınızda bir üretkenlik çarpanı olarak tasarlanmıştır.

## Özellikler

- **Çoklu-Ajan Sistemi**
    - **GitHub Entegrasyonu**: Tam depo yönetimi, sorun takibi ve kod analizi
    - **Perplexity Araştırma**: Gerçek zamanlı web araması ve bilgi toplama
    - **Takvim Yönetimi**: Etkinlik planlama ve toplantı koordinasyonu
    - **Gmail Entegrasyonu**: E-posta yönetimi ve iletişim iş akışları

- **Temel Yetenekler**:
  - Depo yönetimi (oluşturma, klonlama, çatallama, arama)
  - Sorun & PR iş akışı (oluşturma, güncelleme, inceleme, birleştirme, yorum yapma)
  - Gerçek zamanlı web araması ve araştırma
  - Etkinlik planlama ve müsaitlik yönetimi
  - E-posta organizasyonu ve otomatik yanıtlar
  - Platformlar arası iş akışı otomasyonu

- **Gelişmiş Özellikler**:
  - Akış yanıtları ile etkileşimli CLI
  - Konuşma belleği ve bağlam koruması
  - Karmaşık iş akışları için araç zincirleme
  - Oturum özel kullanıcı ve oturum kimlikleri
  - Markdown formatlı yanıtlar
  - Proaktif iş akışı önerileri

- **Üretkenlik Odaklı**:
  - Platformlar arası otomasyon (GitHub sorunları → Takvim etkinlikleri)
  - Araştırma odaklı geliştirme iş akışları
  - Proje yönetimi entegrasyonu
  - Dokümantasyon ve bilgi paylaşımı

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için şu adımları izleyin:

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/mcp_ai_agents/multi_mcp_agent
   ```

2. **Bağımlılıkları yükleyin**:
    ```bash
    pip install -r requirements.txt
    ```

3. **Node.js kurulumunu doğrulayın** (MCP sunucuları için gerekli):
    ```bash
    node --version
    npm --version
    npx --version
    ```
    Node.js yüklü değilse, [nodejs.org](https://nodejs.org/) adresinden indirin

4. **API anahtarlarınızı ayarlayın**:
    Proje dizininde aşağıdaki değişkenlerle bir `.env` dosyası oluşturun:
    ```env
    OPENAI_API_KEY=your-openai-api-key
    GITHUB_PERSONAL_ACCESS_TOKEN=your-github-token
    PERPLEXITY_API_KEY=your-perplexity-api-key
    ```

    - OpenAI API anahtarı alın: https://platform.openai.com/api-keys
    - GitHub Kişisel Erişim Tokeni alın: https://github.com/settings/tokens (`repo`, `user` ve `admin:org` izinleriyle)
    - Perplexity API anahtarı alın: https://www.perplexity.ai/
    - Kurulum gereksinimlerinize göre OpenAI MCP Başlıklarını yapılandırın

5. **Çoklu-MCP Ajanını Çalıştırın**:
    ```bash
    python multi_mcp_agent.py
    ```

6. **Etkileşime Başlayın**:
    - Asistan ortam değişkenlerinizi doğrulayacak
    - Benzersiz kullanıcı ve oturum kimlikleri oluşturacak
    - Tüm MCP sunucularına bağlantıları başlatacak
    - Etkileşimli CLI arayüzünü başlatacak

## Kullanım

1. **Ortam Doğrulama**: Asistan otomatik olarak tüm gerekli API anahtarlarını ve ortam değişkenlerini kontrol eder
2. **Oturum Yönetimi**: Her oturum, takip ve bağlam için benzersiz kullanıcı ve oturum kimlikleri alır
3. **Etkileşimli Komutlar**: Entegre hizmetlerle etkileşim kurmak için doğal dil kullanın:

### Örnek Komutlar

**GitHub İşlemleri**:
- "Son GitHub depolarımı göster"
- "Proje depomda yeni bir sorun oluştur"
- "Depolarımda Python kodu ara"
- "Son pull request'leri incele"

**Araştırma & Bilgi**:
- "Son yapay zeka gelişmelerini ara"
- "Makine öğreniminde güncel konular nelerdir?"
- "FastAPI için dokümantasyon bul"
- "Mikroservisler için en iyi uygulamaları araştır"

**Takvim Yönetimi**:
- "Gelecek hafta için bir toplantı planla"
- "Yaklaşan randevularımı göster"
- "2 saatlik bir toplantı için müsait zaman dilimleri bul"

**Platformlar Arası İş Akışları**:
- "GitHub'da bir sorun oluştur ve takip toplantısı planla"
- "Bir konuyu araştır ve özet belge oluştur"
- "Trend olan depoları bul ve izleme listeme ekle"

4. **Oturum Kontrolü**: Oturumu sonlandırmak için 'exit', 'quit' veya 'bye' yazın

## Mimari

Çoklu-MCP Ajanı şunları kullanır:
- **Agno Çerçevesi**: Ajan orkestrasyonu ve araç yönetimi için
- **OpenAI GPT-4**: Temel dil modeli olarak
- **MCP Sunucuları**: Harici hizmet entegrasyonları için
- **Asenkron Mimari**: Verimli eşzamanlı işlemler için
- **Bellek Sistemi**: Bağlam koruması ve konuşma geçmişi için

## Not

Asistan, Node.js paketlerini kullanarak birden fazla MCP sunucusuna bağlanır. Tüm hizmetler için kararlı bir internet bağlantısı ve geçerli API anahtarlarına sahip olduğunuzdan emin olun. Araç zincirleme yetenekleri, birden fazla platformu kapsayan karmaşık iş akışlarına olanak tanır ve geliştiriciler ve profesyoneller için güçlü bir üretkenlik çarpanı haline getirir.
