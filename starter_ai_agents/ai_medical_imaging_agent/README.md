# 🩻 Tıbbi Görüntüleme Tanı Ajanı

Gemini 2.0 Flash tarafından desteklenen, çeşitli tıbbi görüntülerin AI destekli analizini sağlayan bir Tıbbi Görüntüleme Tanı Ajanı. Ajan, çeşitli tıbbi görüntüleri ve videoları analiz ederek detaylı tanısal içgörüler ve açıklamalar sunan bir tıbbi görüntüleme tanı uzmanı olarak hareket eder.

## Özellikler

- **Kapsamlı Görüntü Analizi**
  - Görüntü Tipi Tanımlama (X-ray, MRI, CT taraması, ultrason)
  - Anatomik Bölge Tespiti
  - Temel Bulgular ve Gözlemler
  - Olası Anormalliklerin Tespiti
  - Görüntü Kalitesi Değerlendirmesi
  - Araştırma ve Referans

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd ai_agent_tutorials/ai_medical_imaging_agent

   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

2. **API Anahtarlarını Yapılandırın**
   - [Google AI Studio](https://aistudio.google.com)'dan Google API anahtarı alın

3. **Uygulamayı Çalıştırın**
   ```bash
   streamlit run ai_medical_imaging.py
   ```

## Analiz Bileşenleri

- **Görüntü Tipi ve Bölge**
  - Görüntüleme modalitesini tanımlar
  - Anatomik bölgeyi belirtir

- **Temel Bulgular**
  - Sistematik gözlem listesi
  - Detaylı görünüm açıklamaları
  - Anormallik vurgulaması

- **Tanısal Değerlendirme**
  - Olası tanıların sıralanması
  - Ayırıcı tanılar
  - Şiddet değerlendirmesi

- **Hasta Dostu Açıklamalar**
  - Basitleştirilmiş terminoloji
  - Detaylı temel prensip açıklamaları
  - Görsel referans noktaları

## Notlar

- Analiz için Gemini 2.0 Flash kullanır
- Stabil internet bağlantısı gerektirir
- Ücretsiz API kullanım maliyeti - Google tarafından günlük 1.500 ücretsiz istek!
- Sadece eğitim ve geliştirme amaçlıdır
- Profesyonel tıbbi tanının yerine geçmez

## Sorumluluk Reddi

Bu araç sadece eğitim ve bilgilendirme amaçlıdır. Tüm analizler nitelikli sağlık profesyonelleri tarafından gözden geçirilmelidir. Sadece bu analize dayanarak tıbbi kararlar vermeyin.