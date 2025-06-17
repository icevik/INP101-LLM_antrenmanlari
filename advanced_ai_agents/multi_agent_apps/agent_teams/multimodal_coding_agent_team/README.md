# 💻 o3-mini ve Gemini ile Çok Modlu AI Kodlama Ajan Ekibi
Yeni o3-mini modeli üzerine inşa edilmiş birden fazla Ajan tarafından desteklenen, kişisel kodlama asistanınız olarak hizmet veren AI destekli bir Streamlit uygulaması. Ayrıca bir kodlama probleminin görüntüsünü yükleyebilir veya metin olarak açıklayabilirsiniz, ve AI ajanı bunu analiz edecek, optimal bir çözüm üretecek ve bunu güvenli bir ortamda çalıştıracaktır.

## Özellikler
#### Çok Modlu Problem Girişi
- Kodlama problemlerinin görüntülerini yükleme (PNG, JPG, JPEG destekler)
- Doğal dilde problem yazma
- Görüntülerden otomatik problem çıkarma
- İnteraktif problem işleme

#### Akıllı Kod Üretimi
- En iyi zaman/alan karmaşıklığı ile optimal çözüm üretimi
- Temiz, dokümante edilmiş Python kodu çıktısı
- Tip ipuçları ve uygun dokümantasyon
- Sınır durumu işleme

#### Güvenli Kod Çalıştırma
- İzole edilmiş kod çalıştırma ortamı
- Gerçek zamanlı çalıştırma sonuçları
- Hata işleme ve açıklamaları
- 30 saniyelik çalıştırma zaman aşımı koruması

#### Çok Ajanlı Mimari
- Görüntü işleme için Görüş Ajanı (Gemini-2.0-flash)
- Çözüm üretimi için Kodlama Ajanı (OpenAI- o3-mini)
- Kod çalıştırma ve sonuç analizi için Çalıştırma Ajanı (OpenAI)
- Güvenli kod çalıştırma için E2B Sandbox

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için aşağıdaki adımları izleyin:
- OpenAI API anahtarı alın: https://platform.openai.com/
- Google (Gemini) API anahtarı alın: https://makersuite.google.com/app/apikey
- E2B API anahtarı alın: https://e2b.dev/docs/getting-started/api-key

1. **Depoyu Klonlayın**
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_coding_agent_team
   ```

2. **Bağımlılıkları Yükleyin**
    ```bash
    pip install -r requirements.txt
    ```

3. **Streamlit uygulamasını çalıştırın**
    ```bash
    streamlit run ai_coding_agent_o3.py
    ```

4. **API Anahtarlarını Yapılandırın**
   - API anahtarlarınızı kenar çubuğuna girin
   - Tam işlevsellik için üç anahtar da (OpenAI, Gemini, E2B) gereklidir

## Kullanım
1. Bir kodlama probleminin görüntüsünü yükleyin VEYA problem açıklamanızı yazın
2. "Çözümü Oluştur ve Çalıştır"a tıklayın
3. Tam dokümantasyonla oluşturulan çözümü görüntüleyin
4. Çalıştırma sonuçlarını ve oluşturulan dosyaları görün
5. Hata mesajlarını veya çalıştırma zaman aşımlarını inceleyin
