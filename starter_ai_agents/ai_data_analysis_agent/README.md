# 📊 AI Veri Analiz Ajanı

Agno Agent framework ve OpenAI'nin gpt-4o modeli kullanılarak oluşturulmuş bir AI veri analiz Ajanı. Bu ajan, kullanıcıların verilerini - csv, excel dosyalarını doğal dil sorguları aracılığıyla analiz etmelerine yardımcı olur. OpenAI'nin dil modelleri ve verimli veri işleme için DuckDB ile desteklenir - SQL uzmanlığı olmayan kullanıcılar için veri analizini erişilebilir kılar.

## Özellikler

- 📤 **Dosya Yükleme Desteği**: 
  - CSV ve Excel dosyalarını yükleme
  - Otomatik veri tipi algılama ve şema çıkarımı
  - Birden fazla dosya formatı desteği

- 💬 **Doğal Dil Sorguları**: 
  - Doğal dil sorularını SQL sorgularına dönüştürme
  - Verileriniz hakkında anında cevaplar alma
  - SQL bilgisi gerekmez

- 🔍 **Gelişmiş Analiz**:
  - Karmaşık veri toplamaları gerçekleştirme
  - Veri filtreleme ve sıralama
  - İstatistiksel özetler oluşturma
  - Veri görselleştirmeleri oluşturma

- 🎯 **Etkileşimli Arayüz**:
  - Kullanıcı dostu Streamlit arayüzü
  - Gerçek zamanlı sorgu işleme
  - Net sonuç sunumu

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd ai_agent_tutorials/ai_data_analysis_agent

   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

2. **API Anahtarlarını Yapılandırın**
   - OpenAI API anahtarını [OpenAI Platform](https://platform.openai.com) adresinden alın

3. **Uygulamayı Çalıştırın**
   ```bash
   streamlit run ai_data_analyst.py
   ```

## Kullanım

1. Yukarıdaki komutu kullanarak uygulamayı başlatın
2. Streamlit kenar çubuğunda OpenAI API anahtarınızı girin
3. Streamlit arayüzü üzerinden CSV veya Excel dosyanızı yükleyin
4. Verileriniz hakkında doğal dilde sorular sorun
5. Sonuçları ve oluşturulan görselleştirmeleri görüntüleyin

