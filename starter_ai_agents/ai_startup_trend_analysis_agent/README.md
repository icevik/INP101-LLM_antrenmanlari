## 📈 AI Startup Trend Analiz Ajanı
AI Startup Trend Analiz Ajanı, girişimciler için yeni trendleri belirleyen, potansiyel pazar boşluklarını ve büyüme fırsatlarını tespit eden, aksiyona dönüştürülebilir içgörüler üreten bir araçtır. Girişimciler bu veri odaklı içgörüleri kullanarak fikirlerini doğrulayabilir, pazar fırsatlarını tespit edebilir ve startup girişimleri hakkında bilinçli kararlar alabilirler. Newspaper4k ve DuckDuckGo'yu birleştirerek startup odaklı makaleleri ve pazar verilerini tarar ve analiz eder. Claude 3.5 Sonnet kullanarak bu bilgileri işler ve girişimcilerin umut verici startup fırsatlarını belirlemelerini sağlar.

### Özellikler
- **Kullanıcı Girdisi**: Girişimciler araştırma için ilgilendikleri belirli startup sektörlerini veya teknolojilerini girebilirler.
- **Haber Toplama**: Bu ajan DuckDuckGo kullanarak son startup haberlerini, fonlama turlarını ve pazar analizlerini toplar.
- **Özet Oluşturma**: Newspaper4k kullanılarak doğrulanmış bilgilerin özetleri oluşturulur.
- **Trend Analizi**: Sistem, analiz edilen hikayelerde startup fonlaması, teknoloji benimseme ve pazar fırsatlarındaki yükselen kalıpları belirler.
- **Streamlit Arayüzü**: Uygulama, kolay etkileşim için Streamlit ile oluşturulmuş kullanıcı dostu bir arayüze sahiptir.

### Nasıl Başlanır
1. **Depoyu klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git 
   cd awesome-llm-apps/ai_agent_tutorials/ai_startup_trend_analysis_agent
   ```

2. **Sanal ortam oluşturun ve aktifleştirin**:
   ```bash
   # macOS/Linux için
   python -m venv venv
   source venv/bin/activate

   # Windows için
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Gerekli paketleri yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Uygulamayı çalıştırın**:
   ```bash
   streamlit run startup_trends_agent.py
   ```

### Önemli Not
- Sistem gelişmiş dil işleme için özellikle Claude'un API'sini kullanır. Anthropic API anahtarınızı [Anthropic'in web sitesinden](https://www.anthropic.com/api) alabilirsiniz.


