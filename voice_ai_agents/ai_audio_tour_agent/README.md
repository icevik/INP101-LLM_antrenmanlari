# 🎧 Kendi Kendine Rehberlik Eden Yapay Zeka Sesli Tur Ajanı

Kullanıcının **konumuna**, **ilgi alanlarına** ve **tur süresine** göre sürükleyici, kendi kendine rehberlik eden sesli turlar oluşturan konuşma ajanı sistemi. OpenAI Agents SDK, gerçek zamanlı bilgi alımı ve doğal konuşma çıktısı için ifadeli TTS kullanılarak çoklu ajan mimarisi üzerine inşa edilmiştir.

---

## 🚀 Özellikler

### 🎙️ Çoklu Ajan Mimarisi

- **Orkestra Ajanı**  
  Genel tur akışını koordine eder, geçişleri yönetir ve tüm uzman ajanlardan içerik toplar.

- **Tarih Ajanı**  
  Otoriter bir sesle içgörülü tarihsel anlatılar sunar.

- **Mimari Ajan**  
  Açıklayıcı ve teknik bir ton kullanarak mimari detayları, stilleri ve tasarım öğelerini vurgular.

- **Kültür Ajanı**  
  Coşkulu bir sesle yerel gelenekleri, gelenekleri ve sanatsal mirası keşfeder.

- **Mutfak Ajanı**  
  Tutkulu ve ilgi çekici bir tonda ikonik yemekleri ve yemek kültürünü anlatır.

---

### 📍 Konum Farkındalıklı İçerik Üretimi

- Kullanıcı tarafından girilen **konuma** göre dinamik içerik üretimi
- İlgili, güncel detayları almak için gerçek zamanlı **web arama entegrasyonu**
- Kullanıcı **ilgi kategorilerine** göre filtrelenmiş kişiselleştirilmiş içerik sunumu

---

### ⏱️ Özelleştirilebilir Tur Süresi

- Seçilebilir tur uzunluğu: **15, 30 veya 60 dakika**
- Zaman tahsisleri kullanıcı ilgi ağırlıklarına ve konum ilgisine göre uyarlanır
- Bölümler arasında iyi tempolu ve orantılı anlatımlar sağlar

---

### 🔊 İfadeli Konuşma Çıktısı

- **Gpt-4o Mini Audio** kullanılarak yüksek kaliteli ses üretimi

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd ai_agent_tutorials/ai_audio_tour_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı Alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run ai_audio_tour_agent.py
```

