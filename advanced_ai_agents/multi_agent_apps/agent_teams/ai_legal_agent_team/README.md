# 👨‍⚖️ AI Hukuk Ajan Ekibi

Hukuki belgeleri analiz etmek ve kapsamlı hukuki içgörüler sağlamak için birden fazla AI ajanı kullanan tam hizmet bir hukuk ekibini simüle eden bir Streamlit uygulaması. Her ajan, araştırma ve sözleşme analizinden stratejik planlamaya kadar farklı bir hukuk uzmanı rolünü temsil eder ve kapsamlı hukuki analiz ve öneriler sunmak için birlikte çalışır.

## Özellikler

- **Özelleştirilmiş Hukuk AI Ajan Ekibi**
  - **Hukuk Araştırmacısı**: İlgili hukuki davaları ve emsal kararları bulmak ve alıntılamak için DuckDuckGo arama aracıyla donatılmıştır. Yüklenen belgelerden belirli bölümlere referanslar vererek kaynaklar ve referanslarla birlikte detaylı araştırma özetleri sunar.
  
  - **Sözleşme Analisti**: Kapsamlı sözleşme incelemesi, önemli şartların, yükümlülüklerin ve potansiyel sorunların belirlenmesi konusunda uzmanlaşmıştır. Detaylı analiz için belgelerden belirli maddelere referans verir.
  
  - **Hukuk Stratejisti**: Hem riskleri hem de fırsatları göz önünde bulundurarak kapsamlı hukuki stratejiler geliştirmeye ve uygulanabilir öneriler sunmaya odaklanır.
  
  - **Ekip Lideri**: Ekip üyeleri arasındaki analizi koordine eder, kapsamlı yanıtların, düzgün kaynaklı önerilerin ve belge bölümlerine özel referansların sağlanmasını sağlar. Tüm üç ajan için Ajan Ekibi koordinatörü olarak görev yapar.

- **Belge Analiz Türleri**
  - Sözleşme İncelemesi - Sözleşme Analisti tarafından yapılır
  - Hukuk Araştırması - Hukuk Araştırmacısı tarafından yapılır
  - Risk Değerlendirmesi - Hukuk Stratejisti, Sözleşme Analisti tarafından yapılır
  - Uyumluluk Kontrolü - Hukuk Stratejisti, Hukuk Araştırmacısı, Sözleşme Analisti tarafından yapılır
  - Özel Sorgular - Ajan Ekibi tarafından yapılır - Hukuk Araştırmacısı, Hukuk Stratejisti, Sözleşme Analisti

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_legal_agent_team
   
   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

2. **API Anahtarlarını Yapılandırın**
   - [OpenAI Platform](https://platform.openai.com)'dan OpenAI API anahtarı alın
   - [Qdrant Cloud](https://cloud.qdrant.io)'dan Qdrant API anahtarı ve URL'sini alın

3. **Uygulamayı Çalıştırın**
   ```bash
   streamlit run legal_agent_team.py
   ```
4. **Arayüzü Kullanın**
   - API kimlik bilgilerini girin
   - Hukuki bir belge yükleyin (PDF)
   - Analiz türünü seçin
   - Gerekirse özel sorgular ekleyin
   - Analiz sonuçlarını görüntüleyin

## Notlar

- Sadece PDF belgelerini destekler
- Analiz için GPT-4 kullanır
- Gömme işlemleri için text-embedding-3-small kullanır
- Kararlı internet bağlantısı gerektirir
- API kullanım maliyetleri uygulanır
