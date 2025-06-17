## 💲 Web Erişimli AI Finans Ajan Ekibi
Bu script, GPT-4o kullanarak sadece 20 satır Python kodu ile finansal analist olarak birlikte çalışan bir AI ajan ekibinin nasıl oluşturulacağını gösterir. Sistem, kapsamlı finansal içgörüler sağlamak için web arama yeteneklerini finansal veri analiz araçlarıyla birleştirir.

### Özellikler
- Özelleştirilmiş rollere sahip çoklu ajan sistemi:
    - Genel internet araştırmaları için Web Ajanı
    - Detaylı finansal analiz için Finans Ajanı
    - Ajanlar arasında koordinasyon için Ekip Ajanı
- YFinance aracılığıyla gerçek zamanlı finansal veri erişimi
- DuckDuckGo kullanarak web arama yetenekleri
- SQLite kullanarak ajan etkileşimlerinin kalıcı depolanması

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_finance_agent_team
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.
- OpenAI API anahtarınızı bir ortam değişkeni olarak ayarlayın:
```bash
export OPENAI_API_KEY='your-api-key-here'
```

4. AI Ajanlar ekibini çalıştırın
```bash
python3 finance_agent_team.py
```

5. Web tarayıcınızı açın ve konsol çıktısında belirtilen URL'ye giderek oyun alanı arayüzü üzerinden AI ajanlar ekibiyle etkileşime geçin.
