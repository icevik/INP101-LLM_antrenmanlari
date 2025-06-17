## 💻 Web Kazıma AI Ajanı
Bu Streamlit uygulaması, OpenAI API ve scrapegraphai kütüphanesini kullanarak bir web sitesini kazımanıza olanak tanır. Sadece OpenAI API anahtarınızı girin, kazımak istediğiniz web sitesinin URL'sini girin ve AI ajanının web sitesinden ne çıkarmasını istediğinizi belirtin.

### Özellikler
- URL sağlayarak herhangi bir web sitesini kazıyabilirsiniz
- Akıllı kazıma için OpenAI'ın LLM'lerini (GPT-3.5-turbo veya GPT-4) kullanabilirsiniz
- AI ajanının ne çıkarmasını istediğinizi belirterek kazıma görevini özelleştirebilirsiniz

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_tools_frameworks/web_scrapping_ai_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı Alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run ai_scrapper.py
```

### Nasıl Çalışır?

- Uygulama, OpenAI dil modellerine erişmek ve kimlik doğrulaması yapmak için kullanılan OpenAI API anahtarınızı girmenizi ister.
- Kazıma görevi için istediğiniz dil modelini (GPT-3.5-turbo veya GPT-4) seçebilirsiniz.
- Kazımak istediğiniz web sitesinin URL'sini sağlanan metin giriş alanına girin.
- AI ajanının web sitesinden ne çıkarmasını istediğinizi belirtmek için bir kullanıcı istemi girin.
- Uygulama, sağlanan URL, kullanıcı istemi ve OpenAI yapılandırmasını kullanarak bir SmartScraperGraph nesnesi oluşturur.
- SmartScraperGraph nesnesi, belirtilen dil modelini kullanarak web sitesini kazır ve istenen bilgileri çıkarır.
- Kazınan sonuçlar, görüntülemeniz için uygulamada gösterilir