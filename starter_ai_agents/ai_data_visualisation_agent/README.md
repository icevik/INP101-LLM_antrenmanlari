# 📊 AI Veri Görselleştirme Ajanı
LLM'ler tarafından desteklenen, kişisel veri görselleştirme uzmanınız olarak çalışan bir Streamlit uygulaması. Veri setinizi yükleyin ve doğal dilde sorular sorun - AI ajanı verilerinizi analiz edecek, uygun görselleştirmeler oluşturacak ve grafikler, istatistikler ve açıklamalar aracılığıyla içgörüler sunacaktır.

## Özellikler
#### Doğal Dil Veri Analizi
- Verileriniz hakkında düz İngilizce ile sorular sorun
- Anında görselleştirmeler ve istatistiksel analizler alın
- Bulgular ve içgörüler hakkında açıklamalar alın
- İnteraktif takip soruları

#### Akıllı Görselleştirme Seçimi
- Otomatik uygun grafik türü seçimi
- Dinamik görselleştirme oluşturma
- İstatistiksel görselleştirme desteği
- Özel grafik biçimlendirme ve stil

#### Çoklu Model AI Desteği
- Karmaşık analizler için Meta-Llama 3.1 405B
- Detaylı içgörüler için DeepSeek V3
- Hızlı analiz için Qwen 2.5 7B
- Gelişmiş sorgular için Meta-Llama 3.3 70B

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için aşağıdaki adımları izleyin:
- Her şeyden önce, ücretsiz Together AI API Anahtarı alın: https://api.together.ai/signin
- Ücretsiz E2B API Anahtarı alın: https://e2b.dev/ ; https://e2b.dev/docs/legacy/getting-started/api-key

1. **Depoyu Klonlayın**
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd ai_agent_tutorials/ai_data_visualisation_agent
   ```
2. **Bağımlılıkları Yükleyin**
    ```bash
    pip install -r requirements.txt
    ```
3. **Streamlit uygulamasını çalıştırın**
    ```bash
    streamlit run ai_data_visualisation_agent.py
    ```