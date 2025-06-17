# 🚀 AI Ürün Lansman İstihbarat Ajanı

Go-To-Market (GTM) ve Ürün-Pazarlama ekipleri için **akıcı bir istihbarat merkezi**.  
**Streamlit + Agno (GPT-4o) + Firecrawl** ile geliştirilen uygulama, dağınık web verilerini özlü, uygulanabilir lansman içgörülerine dönüştürür.

## 3 Özelleştirilmiş Ajan

| Sekme | Ne Alırsınız |
|-----|--------------|
| **Rakip Analiz Ajanı** | Rakibin son lansmanlarının kanıta dayalı analizi – konumlandırma, farklılaştırıcılar, fiyatlandırma ipuçları ve kanal karışımı |
| **Pazar Duyarlılık Ajanı** | 🚀 *olumlu* / ⚠️ *olumsuz* etkenlere göre ayrılmış konsolide sosyal sohbet ve değerlendirme temaları |
| **Lansman Metrikleri Ajanı** | Halka açık KPI'lar – benimseme sayıları, basın kapsamı, niteliksel "buzz" sinyalleri |

Ekstra özellikler:

* 🔑 **Kenar çubuğu anahtar girişi** – OpenAI ve Firecrawl anahtarlarını güvenli bir şekilde girin (type="password")
* 🧠 **Özelleştirilmiş çoklu ajan çekirdeği** – üç uzman ajan daha zengin içgörü için işbirliği yapar
  * 🔍 Ürün Lansman Analisti (GTM stratejisti)
  * 💬 Pazar Duyarlılık Uzmanı (tüketici algısı uzmanı)
  * 📈 Lansman Metrikleri Uzmanı (performans analisti)
* ⚡ **Hızlı eylemler** – UI'a dokunmadan üç analizi tetiklemek için **J/K/L** tuşlarına basın
* 📑 **Otomatik formatlanmış Markdown raporları** – önce madde işaretli özet, sonra genişletilmiş detaylı inceleme
* 🛠️ **Kaynaklar bölümü** – her rapor, taranan veya aranan URL'lerle sona erer

## 🛠️ Teknoloji Yığını

| Katman | Detaylar |
|-------|---------|
| Veri | **Firecrawl** asenkron arama + tarama API'si |
| Ajanlar | FirecrawlTools ile **Agno** (GPT-4o) |
| UI | **Streamlit** geniş düzen, sekmeli iş akışı |
| LLM | **OpenAI GPT-4o** |

## 🚀 Hızlı Başlangıç

1. **Klonlayın** depoyu

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/product_launch_intelligence_agent
```

2. **Yükleyin** bağımlılıkları

```bash
pip install -r requirements.txt
```

3. **API anahtarlarını sağlayın** (seçeneklerden birini seçin)

   • **Ortam değişkenleri** – `.env` dosyası oluşturun:
   ```ini
   OPENAI_API_KEY=sk-************************
   FIRECRAWL_API_KEY=fc-************************
   ```
   • **Uygulama içi kenar çubuğu** – anahtarları güvenli metin girişlerine yapıştırın

4. **Uygulamayı çalıştırın**

```bash
streamlit run product_launch_intelligence_agent.py
```

5. **Göz atın** <http://localhost:8501> – üç analiz sekmesi görmelisiniz.

## 🕹️ Uygulamayı Kullanma

1. Kenar çubuğuna **API anahtarlarını** girin (veya ortamınızda olduğundan emin olun).
2. Ana giriş kutusuna bir **şirket / ürün / hashtag** yazın.
3. Bir sekme seçin ve ilgili **Analiz** düğmesine basın – ajan çalışırken bir döndürücü görünecektir.
4. İki bölümlü analizi inceleyin:
   * Önemli bulguların madde işaretli listesi
   * Genişletilmiş, zengin formatlı rapor (tablolar, çağrı notları, öneriler)
