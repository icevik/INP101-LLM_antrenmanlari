## 📈 Yapay Zeka Yatırım Ajanı
Bu Streamlit uygulaması, Agno'nun Yapay Zeka Ajanı çerçevesi ile oluşturulmuş, iki hisse senedinin performansını karşılaştıran ve detaylı raporlar oluşturan yapay zeka destekli bir yatırım ajanıdır. GPT-4o ve Yahoo Finance verilerini kullanarak, bu uygulama bilinçli yatırım kararları almanıza yardımcı olacak değerli içgörüler sunar.

### Özellikler
- İki hisse senedinin performansını karşılaştırma
- Kapsamlı şirket bilgilerini alma
- En son şirket haberlerini ve analist önerilerini alma
- En son şirket haberlerini ve analist önerilerini alma

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_investment_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı Alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run investment_agent.py
```

### Nasıl Çalışır?

- Uygulamayı çalıştırdığınızda, OpenAI API anahtarınızı girmeniz istenecektir. Bu anahtar, OpenAI dil modeline erişmek ve kimlik doğrulaması yapmak için kullanılır.
- Geçerli bir API anahtarı sağladıktan sonra, Assistant sınıfının bir örneği oluşturulur. Bu asistan, OpenAI'dan GPT-4o dil modelini ve hisse senedi verilerine erişmek için YFinanceTools'u kullanır.
- Karşılaştırmak istediğiniz iki şirketin hisse senedi sembollerini sağlanan metin giriş alanlarına girin.
- Asistan aşağıdaki adımları gerçekleştirecektir:
    - YFinanceTools kullanarak gerçek zamanlı hisse senedi fiyatlarını ve geçmiş verileri alır
    - En son şirket haberlerini ve analist önerilerini getirir
    - Kapsamlı şirket bilgilerini toplar
    - GPT-4 dil modelini kullanarak detaylı bir karşılaştırma raporu oluşturur
- Oluşturulan rapor, yatırım kararlarınızı yönlendirmenize yardımcı olacak değerli içgörüler ve analizler sunarak uygulamada görüntülenecektir.