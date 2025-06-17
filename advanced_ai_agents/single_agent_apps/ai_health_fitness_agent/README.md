# AI Sağlık & Fitness Planlayıcı Ajanı 🏋️‍♂️

**AI Sağlık & Fitness Planlayıcı**, Agno AI Agent framework'ü tarafından desteklenen kişiselleştirilmiş bir sağlık ve fitness Ajanıdır. Bu uygulama, kullanıcıların yaş, kilo, boy, aktivite seviyesi, beslenme tercihleri ve fitness hedefleri gibi girdilerine dayanarak özelleştirilmiş diyet ve fitness planları oluşturur.

## Özellikler

- **Sağlık Ajanı ve Fitness Ajanı**
    - Uygulama, diyet tavsiyesi ve fitness/egzersiz tavsiyesi konularında uzmanlaşmış iki phidata ajanına sahiptir.

- **Kişiselleştirilmiş Diyet Planları**:
  - Detaylı yemek planları oluşturur (kahvaltı, öğle yemeği, akşam yemeği ve atıştırmalıklar).
  - Hidrasyon, elektrolitler ve lif alımı gibi önemli hususları içerir.
  - Keto, Vejetaryen, Düşük Karbonhidrat vb. çeşitli beslenme tercihlerini destekler.

- **Kişiselleştirilmiş Fitness Planları**:
  - Fitness hedeflerine göre özelleştirilmiş egzersiz rutinleri sunar.
  - Isınma, ana antrenman ve soğuma egzersizlerini kapsar.
  - Uygulanabilir fitness ipuçları ve ilerleme takibi tavsiyeleri içerir.

- **Etkileşimli Soru-Cevap**: Kullanıcıların planları hakkında takip soruları sormalarına olanak tanır.

## Gereksinimler

Uygulama aşağıdaki Python kütüphanelerini gerektirir:

- `agno`
- `google-generativeai`
- `streamlit`

Bu bağımlılıkların, belirtilen sürümlerine göre `requirements.txt` dosyası üzerinden yüklendiğinden emin olun.

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için aşağıdaki adımları izleyin:
Her şeyden önce, lütfen Google AI tarafından sağlanan ücretsiz bir Gemini API Anahtarı alın: https://aistudio.google.com/apikey

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_health_fitness_agent
   ```

2. **Bağımlılıkları yükleyin**
    ```bash
    pip install -r requirements.txt
    ```
3. **Streamlit uygulamasını çalıştırın**
    ```bash
    streamlit run health_agent.py
    ```


