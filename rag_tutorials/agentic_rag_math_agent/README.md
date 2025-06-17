# 🧠 Matematik Öğretmeni Ajanı – Geri Bildirim Döngülü Ajan RAG

Bu proje, **JEE seviyesindeki matematik sorularını** adım adım açıklamalarla çözen bir matematik profesörünü simüle etmek için **Ajan-RAG mimarisi** kullanır. Sistem, sorguları akıllıca vektör veritabanı ve web araması arasında yönlendirir, giriş/çıkış güvenlik önlemlerini uygular ve sürekli öğrenme için insan geri bildirimini dahil eder.

## 📌 Özellikler

- ✅ **Giriş Güvenlik Önlemleri** (DSPy): Sadece akademik matematik sorularını kabul eder.
- 📚 **Bilgi Tabanı Araması**: Bilinen soruları eşleştirmek için OpenAI Gömme ile **Qdrant Vektör Veritabanı** kullanır.
- 🌐 **Web Yedekleme**: İyi bir eşleşme bulunamadığında **Tavily API** entegrasyonu.
- ✍️ **GPT-4.1 Açıklamaları**: Adım adım matematik çözümleri üretir.
- 🛡️ **Çıkış Güvenlik Önlemleri**: Doğruluk ve güvenlik için filtreleme.
- 👍 **İnsan Geri Bildirimi**: Kullanıcılar cevapları değerlendirir (Evet/Hayır), gelecekteki öğrenme için kaydedilir.
- 📊 **Kıyaslama**: Ayarlanabilir soru limitleriyle **JEEBench** veri seti üzerinde değerlendirilir.
- 💻 **Streamlit Arayüzü**: Çoklu sekmeli interaktif gösterge paneli.

## 🚀 Mimari Akış
<img width="465" alt="Screenshot 2025-05-04 at 3 45 58 PM" src="https://github.com/user-attachments/assets/c0a9e612-2ef0-413c-b779-c99fe9f48619" />


## 📚 Bilgi Tabanı

- **Veri Seti:** [JEEBench (HuggingFace)](https://huggingface.co/datasets/daman1209arora/jeebench)
- **Vektör Veritabanı:** Qdrant (OpenAI Gömme ile)
- **Depolama:** Gömme işlemlerini kalıcı hale getirmek ve en iyi-1 benzerlik araması yapmak için `llama-index` ile oluşturuldu

## 🌐 Web Araması

- Bilgi tabanında iyi bir eşleşme bulunamadığında yedek arama için **Tavily API** kullanır
- Alınan içerik temiz açıklama için **GPT-4o**'ya aktarılır


## 🔐 Güvenlik Önlemleri

- **Giriş Güvenlik Önlemi (DSPy):** Sadece matematikle ilgili akademik soruları kabul eder
- **Çıkış Güvenlik Önlemi (DSPy):** Halüsinasyon veya konu dışı içeriği engeller


## 👨‍🏫 İnsan Geri Bildirimi

- Streamlit arayüzü öğrencilerin cevabı gördükten sonra 👍 / 👎 vermesine olanak tanır
- Geri bildirim gelecekteki iyileştirmeler için yerel bir JSON dosyasına kaydedilir

## 📊 Kıyaslama

- **50 rastgele JEEBench Matematik Sorusu** üzerinde değerlendirildi
- **Mevcut Doğruluk:** %66
- Kıyaslama sonuçları şuraya kaydedildi: `benchmark/results.csv`


## 🚀 Demo 

Uygulamayı Streamlit ile çalıştırmak için:

```bash
streamlit run app/streamlit.py




