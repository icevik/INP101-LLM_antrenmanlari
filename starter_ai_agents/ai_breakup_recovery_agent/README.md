# 💔 Ayrılık Acısı İyileştirme Ajanı Ekibi / KNOWHY TARADINDAN HAZIRLANMIŞTIR

Bu, kullanıcıların ayrılıklardan duygusal olarak iyileşmelerine yardımcı olmak için özel AI ajanlarından destek, rehberlik ve duygusal çıkış mesajları sağlayan bir AI destekli uygulamadır. Uygulama **Streamlit** ve **Agno** kullanılarak, **Gemini 2.0 Flash (Google Vision Model)** kullanılarak geliştirilmiştir.

## 🚀 Özellikler

- 🧠 **Çoklu Ajan Ekibi:** 
    - **Terapist Ajanı:** Empatik destek ve başa çıkma stratejileri sunar.
    - **Kapanış Ajanı:** Kullanıcıların göndermemesi gereken duygusal mesajları katarzis için yazar.
    - **Rutin Planlayıcı Ajanı:** Duygusal iyileşme için günlük rutinler önerir.
    - **Acımasız Dürüstlük Ajanı:** Ayrılık hakkında doğrudan, net geri bildirim sağlar.
- 📷 **Sohbet Ekran Görüntüsü Analizi:**
    - Analiz için ekran görüntüleri yükleyin.

- 🔑 **API Anahtarı Yönetimi:**
    - Gemini API anahtarlarınızı Streamlit'in kenar çubuğu aracılığıyla güvenli bir şekilde saklayın ve yönetin.
- ⚡ **Paralel Yürütme:** 
    - Ajanlar, kapsamlı sonuçlar için koordinasyon modunda girdileri işler.
- ✅ **Kullanıcı Dostu Arayüz:** 
    - Ajan yanıtlarının kolay etkileşimi ve görüntülenmesiyle basit, sezgisel kullanıcı arayüzü.

---

## 🛠️ Teknoloji Yığını

- **Ön Uç:** Streamlit (Python)
- **AI Modelleri:** Gemini 2.0 Flash (Google Vision Model)
- **Görüntü İşleme:** PIL (ekran görüntülerini görüntülemek için)
- **Metin Çıkarma:** Sohbet ekran görüntülerini analiz etmek için Google'ın Gemini Vision modeli
- **Ortam Değişkenleri:** API anahtarları Streamlit'te `st.session_state` ile yönetilir

---

## 📦 Kurulum

1. **Depoyu Klonlayın:**
   ```bash
   git clone <repository_url>
   cd breakup-recovery-agent-team
   ```

2. **Sanal Ortam Oluşturun (İsteğe Bağlı ama Önerilir):**
   ```bash
   conda create --name <env_name> python=<version>
   conda activate <env_name>
   ```

3. **Bağımlılıkları Yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Streamlit Uygulamasını Çalıştırın:**
   ```bash
   streamlit run app.py
   ```

---

## 🔑 Ortam Değişkenleri

Streamlit kenar çubuğunda **Gemini API anahtarınızı** sağladığınızdan emin olun:

- GEMINI_API_KEY=your_google_gemini_api_key

---

## 🛠️ Kullanım

1. **Duygularınızı Girin:** 
    - Metin alanında nasıl hissettiğinizi açıklayın.
2. **Ekran Görüntüsü Yükleyin (İsteğe Bağlı):**
    - Analiz için bir sohbet ekran görüntüsü (PNG, JPG, JPEG) yükleyin.
3. **Ajanları Çalıştırın:**
    - Çoklu ajan ekibini çalıştırmak için **"İyileşme Desteği Al"** düğmesine tıklayın.
4. **Sonuçları Görüntüleyin:**
    - Bireysel ajan yanıtları görüntülenir.
    - Ekip Lideri tarafından nihai bir özet sağlanır.

---

## 🧑‍💻 Ajanlar Genel Bakış

- **Terapist Ajanı**
    - Empatik destek ve başa çıkma stratejileri sağlar.
    - İçgörüler için **Gemini 2.0 Flash (Google Vision Model)** ve DuckDuckGo araçlarını kullanır.
  
- **Kapanış Ajanı**
    - Duygusal salıverme için gönderilmemiş duygusal mesajlar oluşturur.
    - İçten ve otantik mesajlar sağlar.

- **Rutin Planlayıcı Ajanı**
    - Dengeli aktivitelerle günlük iyileşme rutini oluşturur.
    - Öz yansıma, sosyal etkileşim ve sağlıklı dikkat dağıtıcıları içerir.

- **Acımasız Dürüstlük Ajanı**
    - Ayrılık hakkında doğrudan, nesnel geri bildirim sunar.
    - Şeker kaplaması olmadan gerçekçi dil kullanır.

---


## 📄 Lisans

Bu proje **MIT Lisansı** altında lisanslanmıştır.

---
