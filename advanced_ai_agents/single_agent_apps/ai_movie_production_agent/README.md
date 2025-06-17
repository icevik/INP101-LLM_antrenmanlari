## 🎬 AI Film Yapım Asistanı
Bu Streamlit uygulaması, Claude 3.5 Sonnet modelini kullanarak film fikirlerinizi hayata geçirmenize yardımcı olan yapay zeka destekli bir film yapım asistanıdır. Senaryo yazımı ve oyuncu seçimi süreçlerini otomatikleştirerek, etkileyici film konseptleri oluşturmanızı sağlar.

### Özellikler
- Film fikrinize, türüne ve hedef kitlenize göre senaryo taslakları oluşturur
- Geçmiş performansları ve mevcut durumları göz önünde bulundurarak ana roller için uygun oyuncular önerir
- Özlü bir film konsepti özeti sunar

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_movie_production_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. Anthropic API Anahtarınızı Alın

- [Anthropic hesabı](https://console.anthropic.com) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. SerpAPI Anahtarınızı Alın

- [SerpAPI hesabı](https://serpapi.com/) oluşturun ve API anahtarınızı alın.

5. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run movie_production_agent.py
```

### Nasıl Çalışır?

AI Film Yapım Asistanı üç ana bileşenden oluşur:
- **SenaryoYazarı**: Verilen film fikri ve türüne göre karakter açıklamaları ve önemli olay örgüsü noktaları içeren etkileyici bir senaryo taslağı geliştirir.
- **OyuncuSeçimYönetmeni**: Geçmiş performansları ve mevcut durumları göz önünde bulundurarak ana roller için uygun oyuncular önerir.
- **FilmYapımcısı**: Tüm süreci yönetir, SenaryoYazarı ve OyuncuSeçimYönetmeni arasında koordinasyon sağlar ve özlü bir film konsepti özeti sunar.