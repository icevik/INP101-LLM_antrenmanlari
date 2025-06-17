# 🔍 AI Alan Derin Araştırma Ajanı

Agno Agent framework, Together AI'nin Qwen modeli ve Composio araçları kullanılarak geliştirilmiş ileri düzey bir AI araştırma ajanı. Bu ajan, kullanıcıların herhangi bir konu hakkında kapsamlı araştırma yapmasına yardımcı olur. Araştırma soruları oluşturur, birden fazla arama motoru aracılığıyla cevaplar bulur ve Google Docs entegrasyonu ile profesyonel raporlar derler.

## Özellikler

- 🧠 **Akıllı Soru Oluşturma**:

  - Konunuz hakkında otomatik olarak 5 özel araştırma sorusu oluşturur
  - Soruları belirttiğiniz alana göre özelleştirir
  - Net araştırma sonuçları için evet/hayır sorularına odaklanır
- 🔎 **Çoklu Kaynak Araştırması**:

  - Kapsamlı web sonuçları için Tavily Search kullanır
  - Daha derin analiz için Perplexity AI'dan yararlanır
  - Kapsamlı araştırma için birden fazla kaynağı birleştirir
- 📊 **Profesyonel Rapor Oluşturma**:

  - Araştırma bulgularını McKinsey tarzı bir rapora derler
  - İçeriği yönetici özeti, analiz ve sonuç ile yapılandırır
  - Tam raporu içeren bir Google Doc oluşturur
- 🖥️ **Kullanıcı Dostu Arayüz**:

  - Sezgisel iş akışı ile temiz Streamlit arayüzü
  - Gerçek zamanlı ilerleme takibi
  - Detaylı sonuçları görüntülemek için genişletilebilir bölümler

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**

   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_domain_deep_research_agent

   # Bağımlılıkları yükleyin
   pip install -r requirements.txt

   composio add googledocs
   composio add perplexityai
   ```
2. **API Anahtarlarını Yapılandırma**

   - Together AI API anahtarını [Together AI](https://together.ai)'dan alın
   - Composio API anahtarını [Composio](https://composio.ai)'dan alın
   - Bunları `.env` dosyasına ekleyin veya uygulama kenar çubuğuna girin
3. **Uygulamayı Çalıştırma**

   ```bash
   streamlit run ai_domain_deep_research_agent.py
   ```

## Kullanım

1. Yukarıdaki komutu kullanarak uygulamayı başlatın
2. Kenar çubuğuna Together AI ve Composio API anahtarlarınızı girin
3. Ana arayüzde araştırma konunuzu ve alanınızı girin
4. Özel sorular oluşturmak için "Araştırma Sorularını Oluştur"a tıklayın
5. Soruları gözden geçirin ve araştırma sürecini başlatmak için "Araştırmayı Başlat"a tıklayın
6. Araştırma tamamlandığında, profesyonel bir rapor oluşturmak için "Final Raporu Derle"ye tıklayın
7. Raporu uygulamada görüntüleyin ve Google Docs'ta erişin

## Teknik Detaylar

- **Agno Framework**: AI ajanları oluşturmak ve yönetmek için kullanılır
- **Together AI**: İleri düzey dil işleme için Qwen 3 235B modelini sağlar
- **Composio Araçları**: Arama motorları ve Google Docs işlevselliğini entegre eder
- **Streamlit**: Etkileşimli öğelerle kullanıcı arayüzünü güçlendirir

## Örnek Kullanım Alanları

- **Akademik Araştırma**: Çeşitli disiplinlerde akademik konular hakkında hızlıca bilgi toplayın
- **Pazar Analizi**: Pazar trendlerini, rakipleri ve endüstri gelişmelerini araştırın
- **Politika Araştırması**: Politika etkilerini ve tarihsel bağlamı analiz edin
- **Teknoloji Değerlendirmesi**: Yeni teknolojileri ve potansiyel etkilerini araştırın

## Bağımlılıklar

- agno
- composio_agno
- streamlit
- python-dotenv

## Lisans

Bu proje, awesome-llm-apps koleksiyonunun bir parçasıdır ve MIT Lisansı altında kullanılabilir.
