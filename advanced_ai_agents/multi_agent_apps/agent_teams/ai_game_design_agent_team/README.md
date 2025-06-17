# AI Oyun Tasarım Ajan Ekibi 🎮

AI Oyun Tasarım Ajan Ekibi, [AG2](https://github.com/ag2ai/ag2?tab=readme-ov-file)(eski adıyla AutoGen)'nin AI Ajan çerçevesi tarafından desteklenen işbirlikçi bir oyun tasarım sistemidir. Bu uygulama, oyun türü, hedef kitle, sanat stili ve teknik gereksinimler gibi kullanıcı girdilerine dayanarak, her biri oyun tasarımının farklı yönlerine odaklanan birden fazla özelleştirilmiş AI ajanının koordinasyonu yoluyla kapsamlı oyun konseptleri üretir. Bu, AG2'nin yeni sürü özelliği üzerinden initiate_chat() metodu ile çalıştırılır.

## Özellikler

- **Özelleştirilmiş Oyun Tasarım Ajan Ekibi**
    - 🎭 **Hikaye Ajanı**: Karakter geliştirme, olay örgüsü, diyalog yazımı ve evren yaratımı dahil olmak üzere anlatı tasarımı ve dünya inşası konusunda uzmanlaşmıştır
    - 🎮 **Oynanış Ajanı**: Oyuncu ilerlemesi, savaş sistemleri, kaynak yönetimi ve dengeleme dahil olmak üzere oyun mekanikleri ve sistem tasarımına odaklanır
    - 🎨 **Görsel Ajan**: Kullanıcı arayüzü/deneyimi, karakter/çevre sanat stili, ses efektleri ve müzik kompozisyonu dahil olmak üzere sanat yönetimi ve ses tasarımını ele alır
    - ⚙️ **Teknik Ajan**: Motor seçimi, optimizasyon stratejileri, ağ gereksinimleri ve geliştirme yol haritası dahil olmak üzere teknik mimari ve uygulama rehberliği sağlar
    - 🎯 **Görev Ajanı**: Tüm özelleştirilmiş ajanlar arasında koordinasyon sağlar ve farklı oyun yönlerinin uyumlu entegrasyonunu sağlar

- **Kapsamlı Oyun Tasarım Çıktıları**:
  - Detaylı anlatı ve dünya inşa unsurları
  - Temel oyun mekanikleri ve sistemleri
  - Görsel ve ses yönü
  - Teknik özellikler ve gereksinimler
  - Geliştirme zaman çizelgesi ve bütçe değerlendirmeleri
  - Ekipten tutarlı oyun tasarımı

- **Özelleştirilebilir Girdi Parametreleri**:
  - Oyun türü ve hedef kitle
  - Sanat stili ve görsel tercihler
  - Platform gereksinimleri
  - Geliştirme kısıtlamaları (zaman, bütçe)
  - Temel mekanikler ve oynanış özellikleri

- **Etkileşimli Sonuçlar**: 
   - Her ajandan oyun tasarım fikirlerinin hızlı gösterimi
   - Detaylı sonuçlar kolay gezinme ve referans için genişletilebilir bölümlerde sunulur

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için şu adımları izleyin:

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_game_design_agent_team
   ```

2. **Bağımlılıkları Yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

3. **OpenAI API Anahtarını Ayarlayın**:
   - [OpenAI platformundan](https://platform.openai.com) bir OpenAI API anahtarı alın
   - Bu anahtarı uygulama çalışırken kenar çubuğuna gireceksiniz

4. **Streamlit Uygulamasını Çalıştırın**:
   ```bash
   streamlit run ai_game_design_agent_team/game_design_agent_team.py
   ```

## Kullanım

1. Kenar çubuğuna OpenAI API anahtarınızı girin
2. Oyun detaylarını doldurun:
   - Arka plan atmosferi ve ortam
   - Oyun türü ve hedef kitle
   - Görsel stil tercihleri
   - Teknik gereksinimler
   - Geliştirme kısıtlamaları
3. Tüm ajanlardan kapsamlı tasarım dokümantasyonu almak için "Oyun Konsepti Oluştur"a tıklayın
4. Oyun tasarımının her yönü için genişletilebilir bölümlerdeki çıktıları inceleyin
