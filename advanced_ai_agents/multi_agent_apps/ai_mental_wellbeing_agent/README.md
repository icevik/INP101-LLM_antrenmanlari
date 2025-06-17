# AI Mental Sağlık Ajanı Ekibi 🧠

AI Mental Sağlık Ajanı Ekibi, [AG2](https://github.com/ag2ai/ag2?tab=readme-ov-file)(eski adıyla AutoGen)'nin AI Ajan çerçevesi ile desteklenen bir mental sağlık değerlendirme ve rehberlik sistemidir. Bu uygulama, kullanıcıların duygusal durumu, stres seviyeleri, uyku düzenleri ve mevcut semptomları gibi girdilere dayanarak, özelleştirilmiş mental sağlık desteği sunan özel AI ajanlarının koordinasyonu ile çalışır. Bu uygulama, AG2'nin yeni sürü özelliği üzerinden initiate_swarm_chat() metodu ile çalıştırılır.

## Özellikler

- **Özelleştirilmiş Mental Sağlık Destek Ekibi**
    - 🧠 **Değerlendirme Ajanı**: Duygusal durumu ve psikolojik ihtiyaçları klinik hassasiyet ve empati ile analiz eder
    - 🎯 **Aksiyon Ajanı**: Acil eylem planları oluşturur ve kullanıcıları uygun kaynaklara yönlendirir
    - 🔄 **Takip Ajanı**: Uzun vadeli destek stratejileri ve önleme planları tasarlar

- **Kapsamlı Mental Sağlık Desteği**:
  - Detaylı psikolojik değerlendirme
  - Acil başa çıkma stratejileri
  - Kaynak önerileri
  - Uzun vadeli destek planlaması
  - Kriz önleme stratejileri
  - İlerleme izleme sistemleri

- **Özelleştirilebilir Girdi Parametreleri**:
  - Mevcut duygusal durum
  - Uyku düzenleri
  - Stres seviyeleri
  - Destek sistemi bilgileri
  - Son yaşam değişiklikleri
  - Mevcut semptomlar

- **İnteraktif Sonuçlar**: 
   - Gerçek zamanlı değerlendirme özetleri
   - Genişletilebilir bölümlerde detaylı öneriler
   - Net eylem adımları ve kaynaklar
   - Uzun vadeli destek stratejileri

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için şu adımları izleyin:

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/ai_mental_wellbeing_agent
   ```

2. **Bağımlılıkları Yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ortam Dosyası Oluşturun**:
   Proje dizininde bir `.env` dosyası oluşturun:
   ```bash
   echo "AUTOGEN_USE_DOCKER=0" > .env
   ```
   Bu, AutoGen'de kod çalıştırma için Docker gereksinimini devre dışı bırakır.

4. **OpenAI API Anahtarı Ayarlayın**:
   - [OpenAI platformundan](https://platform.openai.com) bir OpenAI API anahtarı alın
   - Bu anahtarı uygulama çalışırken kenar çubuğuna gireceksiniz

5. **Streamlit Uygulamasını Çalıştırın**:
   ```bash
   streamlit run ai_mental_wellbeing_agent.py
   ```

## ⚠️ Önemli Uyarı

Bu uygulama bir destek aracıdır ve profesyonel mental sağlık bakımının yerini almaz. Kendine zarar verme düşünceleri veya ciddi bir kriz yaşıyorsanız:

- Ulusal Kriz Hattını Arayın: 988
- Acil Servisleri Arayın: 911
- Hemen profesyonel yardım alın

