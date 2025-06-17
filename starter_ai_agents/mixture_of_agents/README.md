# Mixture-of-Agents LLM Uygulaması

Bu uygulama, birden fazla büyük dil modelini (LLM) kullanarak tek bir soruya daha kapsamlı ve dengeli yanıtlar üreten bir Streamlit uygulamasıdır.

## 🚀 Özellikler

- **Çoklu Model Desteği**: 4 farklı açık kaynak LLM'i paralel olarak kullanır
- **Akıllı Toplama**: Tüm model yanıtlarını tek bir yüksek kaliteli yanıtta birleştirir
- **Gerçek Zamanlı Streaming**: Toplanmış yanıt gerçek zamanlı olarak gösterilir
- **Kullanıcı Dostu Arayüz**: Streamlit tabanlı sezgirel web arayüzü
- **Mobil Uyumlu**: Mobil cihazlar için optimize edilmiş tasarım

## 🛠️ Kullanılan Modeller

### Referans Modeller:
- **Qwen/Qwen2-72B-Instruct**: Alibaba'nın en gelişmiş modeli
- **Qwen/Qwen1.5-72B-Chat**: Qwen serisinin önceki versiyonu
- **mistralai/Mixtral-8x22B-Instruct-v0.1**: Mistral AI'ın Mixture of Experts modeli
- **databricks/dbrx-instruct**: Databricks'in açık kaynak modeli

### Toplayıcı Model:
- **mistralai/Mixtral-8x22B-Instruct-v0.1**: Tüm yanıtları sentezler

## 📋 Gereksinimler

```txt
streamlit
together
asyncio
```

## 🔧 Kurulum

1. **Depoyu klonlayın:**
```bash
git clone <repository-url>
cd starter_ai_agents/mixture_of_agents
```

2. **Gerekli paketleri yükleyin:**
```bash
pip install streamlit together
```

3. **Together API anahtarı alın:**
   - [Together AI](https://together.ai/) hesabı oluşturun
   - API anahtarınızı alın

## 🚀 Kullanım

1. **Uygulamayı başlatın:**
```bash
streamlit run mixture-of-agents.py
```

2. **Tarayıcınızda açılan arayüzde:**
   - Together API anahtarınızı girin
   - Sorunuzu yazın
   - "Yanıt Al" butonuna tıklayın

3. **Sonuçları görüntüleyin:**
   - Her modelin bireysel yanıtları expandable bölümlerde gösterilir
   - Toplanmış final yanıt gerçek zamanlı olarak stream edilir

## 🔄 Nasıl Çalışır?

1. **Paralel İşleme**: Kullanıcı sorusu 4 farklı modele eş zamanlı gönderilir
2. **Bireysel Yanıtlar**: Her model kendi perspektifinden yanıt üretir
3. **Akıllı Sentez**: Toplayıcı model tüm yanıtları analiz eder ve:
   - Yanlış bilgileri filtreler
   - En doğru bilgileri birleştirir
   - Tutarlı ve kapsamlı bir yanıt oluşturur
4. **Gerçek Zamanlı Gösterim**: Final yanıt streaming olarak gösterilir

## 📱 Mobil Optimizasyon

Uygulama mobil cihazlar için optimize edilmiştir:
- Responsive tasarım
- Touch-friendly arayüz elementleri
- Mobil ekranlar için uygun boyutlandırma

## ⚙️ Yapılandırma

### Model Parametreleri:
- **Temperature**: 0.7 (yaratıcılık dengesi)
- **Max Tokens**: 512 (yanıt uzunluğu limiti)
- **Stream**: True (gerçek zamanlı gösterim)

### Sistem Promptu:
Toplayıcı model, yanıtları sentezlerken şu kriterleri kullanır:
- Eleştirel değerlendirme
- Yanlış bilgi filtreleme
- Kapsamlı ve tutarlı yanıt oluşturma
- En yüksek doğruluk standartları

## 🔒 Güvenlik

- API anahtarları güvenli şekilde işlenir
- Şifreli input alanları kullanılır
- Hassas bilgiler loglanmaz

## 🐛 Sorun Giderme

### Yaygın Sorunlar:

1. **API Anahtarı Hatası:**
   - Together API anahtarınızın geçerli olduğundan emin olun
   - Hesap bakiyenizi kontrol edin

2. **Model Yanıt Vermiyor:**
   - İnternet bağlantınızı kontrol edin
   - Together AI servis durumunu kontrol edin

3. **Streamlit Hatası:**
   - Streamlit'in en son versiyonunu kullandığınızdan emin olun
   - Port çakışması varsa farklı port kullanın

## 📈 Performans İpuçları

- **Kısa Sorular**: Daha hızlı yanıt için sorularınızı net tutun
- **Paralel İşleme**: 4 model eş zamanlı çalıştığı için tek model kullanımından 4x daha verimli
- **Streaming**: Yanıtları beklemeden görmeye başlayabilirsiniz

## 🤝 Katkıda Bulunma

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -am 'Yeni özellik eklendi'`)
4. Branch'i push edin (`git push origin feature/yeni-ozellik`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 🙏 Teşekkürler

- **Together AI**: API hizmeti için
- **Streamlit**: Web arayüzü framework'ü için
- **Açık Kaynak Topluluk**: Kullanılan modeller için

---

**Not**: Bu uygulama eğitim amaçlıdır. Üretim ortamında kullanmadan önce ek güvenlik ve performans optimizasyonları yapmanız önerilir. 