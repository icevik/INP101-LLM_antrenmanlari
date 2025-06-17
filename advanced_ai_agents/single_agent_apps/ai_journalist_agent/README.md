## 🗞️ AI Gazeteci Ajanı
Bu Streamlit uygulaması, OpenAI GPT-4o kullanarak yüksek kaliteli makaleler üreten yapay zeka destekli bir gazeteci ajanıdır. Herhangi bir konuda ikna edici içerik oluşturmanıza olanak tanıyan araştırma, yazma ve düzenleme sürecini otomatikleştirir.

### Özellikler
- Verilen bir konu hakkında web'de ilgili bilgileri arar
- İyi yapılandırılmış, bilgilendirici ve ilgi çekici makaleler yazar
- New York Times'ın yüksek standartlarını karşılamak için oluşturulan içeriği düzenler ve iyileştirir

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_journalist_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı Alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. SerpAPI Anahtarınızı Alın

- [SerpAPI hesabı](https://serpapi.com/) oluşturun ve API anahtarınızı alın.

5. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run journalist_agent.py
```

### Nasıl Çalışır?

AI Gazeteci Ajanı üç ana bileşenden oluşur:
- Arayıcı: Verilen konuya göre arama terimleri oluşturmak ve SerpAPI kullanarak web'de ilgili URL'leri aramaktan sorumludur.
- Yazar: NewspaperToolkit kullanarak sağlanan URL'lerden metni alır ve çıkarılan bilgilere dayanarak yüksek kaliteli bir makale yazar.
- Editör: Arayıcı ve Yazar arasındaki iş akışını koordine eder ve oluşturulan makalenin son düzenlemesini ve iyileştirmesini gerçekleştirir.

