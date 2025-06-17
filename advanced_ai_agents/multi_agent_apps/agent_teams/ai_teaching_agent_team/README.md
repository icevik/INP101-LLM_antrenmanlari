# 👨‍🏫 AI Öğretim Ajanı Ekibi

Profesyonel bir öğretim kadrosu gibi işbirliği yapan özelleşmiş AI öğretim ajanlarını bir araya getiren bir Streamlit uygulaması. Her ajan özelleşmiş bir eğitimci olarak görev yapar: müfredat tasarımcısı, öğrenme yolu uzmanı, kaynak kütüphanecisi ve uygulama eğitmeni - Google Docs üzerinden tam bir eğitim deneyimi oluşturmak için birlikte çalışırlar.

## 🪄 AI Öğretim Ajanı Ekibinizle Tanışın

#### 🧠 Profesör Ajanı
- Google Docs'ta temel bilgi tabanı oluşturur
- İçeriği uygun başlıklar ve bölümlerle düzenler
- Detaylı açıklamalar ve örnekler içerir
- Çıktı: İçindekiler tablosu olan kapsamlı bilgi tabanı dokümanı

#### 🗺️ Akademik Danışman Ajanı
- Yapılandırılmış bir Google Doc'ta öğrenme yolunu tasarlar
- İlerleyici kilometre taşları oluşturur
- Zaman tahminleri ve ön koşulları içerir
- Çıktı: Net ilerleme yolları olan görsel yol haritası dokümanı

#### 📚 Araştırma Kütüphanecisi Ajanı
- Düzenli bir Google Doc'ta kaynakları derler
- Akademik makalelere ve öğreticilere bağlantılar ekler
- Açıklamalar ve zorluk seviyeleri ekler
- Çıktı: Kalite derecelendirmeleri ile kategorize edilmiş kaynak listesi

#### ✍️ Öğretim Asistanı Ajanı
- Etkileşimli bir Google Doc'ta alıştırmalar geliştirir
- Yapılandırılmış uygulama bölümleri oluşturur
- Çözüm kılavuzları içerir
- Çıktı: Cevapları olan tam uygulama çalışma kitabı

## Nasıl Çalıştırılır

1. Depoyu klonlayın
  ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd ai_agent_tutorials/ai_personal_learning_agent

   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

## Yapılandırma - ÖNEMLİ ADIM

1. OpenAI API Anahtarınızı Alın
- [OpenAI Platform](https://platform.openai.com/)'da bir hesap oluşturun
- API Anahtarları bölümüne gidin
- Yeni bir API anahtarı oluşturun

2. Composio API Anahtarınızı Alın
- [Composio Platform](https://composio.ai/)'da bir hesap oluşturun
- **ÖNEMLİ** - Uygulamayı kullanabilmeniz için google docs ve composio ile yeni bir bağlantı ID'si oluşturmanız gerekiyor. Bunu yapmak için aşağıdaki iki adımı izleyin:  
  - composio add googledocs (TERMİNALDE)
  - Yeni bir bağlantı oluşturun
  - OAUTH2'yi seçin
  - Google Hesabını seçin ve Tamam'a tıklayın
  - Composio hesap web sitesinde, uygulamalara gidin, google docs aracını seçin ve [entegrasyon oluştur'a tıklayın](https://app.composio.dev/app/googledocs) (mor düğme) ve varsayılan googledocs bağlantı düğmesini deneyin ve işimiz bitti.

3. [SerpAPI Key](https://serpapi.com/) için kaydolun ve alın

## Nasıl Kullanılır? 

1. Streamlit uygulamasını başlatın
```bash
streamlit run teaching_agent_team.py
```

2. Uygulamayı kullanın
- Kenar çubuğuna OpenAI API anahtarınızı girin (ortamda ayarlanmamışsa)
- Kenar çubuğuna Composio API anahtarınızı girin
- Öğrenmek istediğiniz bir konuyu yazın (örn. "Python Programlama", "Makine Öğrenmesi")
- "Öğrenme Planı Oluştur"a tıklayın
- Ajanların kişiselleştirilmiş öğrenme planınızı oluşturmasını bekleyin
- Sonuçları ve terminal çıktısını arayüzde görüntüleyin
