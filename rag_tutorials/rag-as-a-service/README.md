## 🖇️ Claude 3.5 Sonnet ile RAG Hizmeti
Claude 3.5 Sonnet ve Ragie.ai kullanarak üretim ortamına hazır bir Retrieval-Augmented Generation (RAG) hizmeti oluşturun ve dağıtın. Bu uygulama, 50 satırdan az Python kodu ile kullanıcı dostu bir Streamlit arayüzüne sahip bir belge sorgulama sistemi oluşturmanıza olanak tanır.

### Özellikler
- Üretim ortamına hazır RAG pipeline'ı
- Yanıt üretimi için Claude 3.5 Sonnet entegrasyonu
- URL'lerden belge yükleme
- Gerçek zamanlı belge sorgulama
- Hem hızlı hem de doğru belge işleme modları desteği

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/rag-as-a-service
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. Anthropic API ve Ragie API Anahtarınızı alın

- [Anthropic hesabı](https://console.anthropic.com/) oluşturun ve API anahtarınızı alın
- [Ragie hesabı](https://www.ragie.ai/) oluşturun ve API anahtarınızı alın

4. Streamlit uygulamasını çalıştırın
```bash
streamlit run rag_app.py
```