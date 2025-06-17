## 🎯 AI Lead Generation Agent - Firecrawl'ın Extract Endpoint'i ile Güçlendirilmiş

AI Lead Generation Agent, Quora'dan potansiyel müşteri adaylarını bulma ve değerlendirme sürecini otomatikleştirir. Firecrawl'ın arama ve yeni Extract endpoint'ini kullanarak ilgili kullanıcı profillerini tanımlar, değerli bilgileri çıkarır ve bunları Google Sheets'te yapılandırılmış bir formatta düzenler. Bu ajan, satış ve pazarlama ekiplerinin hedefli müşteri listelerini verimli bir şekilde oluşturmasına yardımcı olurken manuel araştırma saatlerini kurtarır.

### Özellikler
- **Hedefli Arama**: Arama kriterlerinize göre ilgili Quora URL'lerini bulmak için Firecrawl'ın arama endpoint'ini kullanır
- **Akıllı Çıkarma**: Quora profillerinden kullanıcı bilgilerini çekmek için Firecrawl'ın yeni Extract endpoint'inden yararlanır
- **Otomatik İşleme**: Çıkarılan kullanıcı bilgilerini temiz, yapılandırılmış bir formata dönüştürür
- **Google Sheets Entegrasyonu**: Müşteri bilgileriyle Google Sheets'i otomatik olarak oluşturur ve doldurur
- **Özelleştirilebilir Kriterler**: Nişiniz için ideal müşteri adaylarını bulmak üzere belirli arama parametrelerini tanımlamanıza olanak tanır

### Nasıl Başlanır
1. **Depoyu klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_lead_generation_agent
   ```
3. **Gerekli paketleri yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Composio'da yapılması gereken önemli şey**:
    - terminalde şu komutu çalıştırın: `composio add googlesheets`
    - Composio kontrol panelinizde yeni bir Google Sheets entegrasyonu oluşturun ve aktif entegrasyonlar/bağlantılar sekmesinde aktif olduğundan emin olun

5. **API anahtarlarınızı ayarlayın**:
   - Firecrawl API anahtarınızı [Firecrawl'ın web sitesinden](https://www.firecrawl.dev/app/api-keys) alın
   - Composio API anahtarınızı [Composio'nun web sitesinden](https://composio.ai) alın
   - OpenAI API anahtarınızı [OpenAI'nin web sitesinden](https://platform.openai.com/api-keys) alın

6. **Uygulamayı çalıştırın**:
   ```bash
   streamlit run ai_lead_generation_agent.py
   ```

