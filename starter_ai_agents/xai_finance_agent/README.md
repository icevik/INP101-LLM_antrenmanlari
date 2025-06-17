## 📊 xAI Grok ile AI Finans Ajanı
Bu uygulama, xAI'nin Grok modeli ile desteklenen, gerçek zamanlı hisse senedi verilerini web arama yetenekleriyle birleştiren bir finansal analiz ajanı oluşturur. Etkileşimli bir oyun alanı arayüzü aracılığıyla yapılandırılmış finansal içgörüler sunar.

### Özellikler

- xAI'nin Grok-beta modeli ile desteklenir
- YFinance üzerinden gerçek zamanlı hisse senedi verisi analizi
- DuckDuckGo aracılığıyla web arama yetenekleri
- Finansal veriler için tablolarla biçimlendirilmiş çıktı
- Etkileşimli oyun alanı arayüzü

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/ai_agent_tutorials/xai_finance_agent
```

2. Gerekli bağımlılıkları yükleyin:

```bash
cd awesome-llm-apps/ai_agent_tutorials/xai_finance_agent
pip install -r requirements.txt
```

3. OpenAI API Anahtarınızı alın

- [xAI API hesabı](https://console.x.ai/) için kaydolun
- XAI_API_KEY ortam değişkeninizi ayarlayın.
```bash
export XAI_API_KEY='your-api-key-here'
```

4. AI Ajanlarını çalıştırın
```bash
python xai_finance_agent.py
```

5. Web tarayıcınızı açın ve konsol çıktısında belirtilen URL'ye giderek oyun alanı arayüzü üzerinden AI finans ajanıyla etkileşime geçin.
