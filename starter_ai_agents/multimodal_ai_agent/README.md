## 🧬 Çok Modlu Yapay Zeka Ajanı

Google'ın Gemini 2.0 modelini kullanarak video analizi ve web arama yeteneklerini birleştiren bir Streamlit uygulaması. Bu ajan, yüklenen videoları analiz edebilir ve görsel anlama ile web aramasını birleştirerek soruları yanıtlayabilir.

### Özellikler

- Gemini 2.0 Flash kullanarak video analizi
- DuckDuckGo üzerinden web araştırma entegrasyonu
- Birden fazla video formatı desteği (MP4, MOV, AVI)
- Gerçek zamanlı video işleme
- Görsel ve metinsel analiz kombinasyonu

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd ai_agent_tutorials/multimodal_ai_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. Google Gemini API Anahtarınızı alın

- [Google AI Studio hesabı](https://aistudio.google.com/apikey) oluşturun ve API anahtarınızı alın.

4. Gemini API Anahtarınızı ortam değişkeni olarak ayarlayın

```bash
GOOGLE_API_KEY=your_api_key_here
```

5. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run multimodal_agent.py
```
