## 📡 RouteLLM Sohbet Uygulaması

> Not: Bu proje, farklı dil modelleri arasında akıllı yönlendirme sağlayan açık kaynaklı [RouteLLM kütüphanesinden](https://github.com/lm-sys/RouteLLM/tree/main) ilham alınmıştır.

Bu Streamlit uygulaması, görevin karmaşıklığına göre farklı dil modelleri arasında akıllı yönlendirme yapan RouteLLM sisteminin kullanımını göstermektedir. Kullanıcıların AI modelleriyle etkileşime girebileceği bir sohbet arayüzü sunar ve uygulama her sorgu için en uygun modeli otomatik olarak seçer.

### Özellikler
- AI modelleriyle etkileşim için sohbet arayüzü
- RouteLLM kullanarak otomatik model seçimi
- GPT-4 ve Meta-Llama 3.1 modellerini kullanır
- Model bilgileriyle birlikte sohbet geçmişini gösterir

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_tools_frameworks/llm_router_app
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. API anahtarlarınızı ayarlayın:

```bash
os.environ["OPENAI_API_KEY"] = "your_openai_api_key"
os.environ['TOGETHERAI_API_KEY'] = "your_togetherai_api_key"
```
Not: Üretim ortamında, API anahtarlarını doğrudan kodlamak yerine ortam değişkenleri veya güvenli bir yapılandırma yönetim sistemi kullanmanız önerilir.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run llm_router.py
```

### Nasıl Çalışır?

1. RouteLLM Başlatma: Uygulama, RouteLLM kontrolcüsünü iki modelle başlatır:
    - Güçlü model: GPT-4 (mini)
    - Zayıf model: Meta-Llama 3.1 70B Instruct Turbo

2. Sohbet Arayüzü: Kullanıcılar sohbet arayüzü aracılığıyla mesaj girebilir.

3. Model Seçimi: RouteLLM, kullanıcının sorgusunun karmaşıklığına göre uygun modeli otomatik olarak seçer.

4. Yanıt Üretimi: Seçilen model, kullanıcının girdisine yanıt üretir.

5. Görüntüleme: Uygulama, hangi modelin kullanıldığı bilgisiyle birlikte yanıtı gösterir.

6. Geçmiş: Sohbet geçmişi, her yanıt için model bilgileri de dahil olmak üzere korunur ve gösterilir.