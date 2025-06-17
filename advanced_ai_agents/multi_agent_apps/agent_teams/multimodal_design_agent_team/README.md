# Çok Modlu AI Tasarım Ajan Ekibi

Google'ın Gemini modeli ile çalışan özelleştirilmiş AI ajanlarından oluşan bir ekip kullanarak kapsamlı tasarım analizi sağlayan bir Streamlit uygulaması.

Bu uygulama, ürününüzün ve rakiplerinizin UI/UX tasarımlarının kapsamlı analizini sağlamak için görsel anlama, kullanıcı deneyimi değerlendirmesi ve pazar araştırması içgörülerini birleştiren birden fazla özelleştirilmiş AI ajanı kullanır.

## Özellikler

- **Özelleştirilmiş AI Ajan Ekibi**

   - 🎨 **Görsel Tasarım Ajanı**: Tasarım öğelerini, desenleri, renk şemalarını, tipografiyi ve görsel hiyerarşiyi değerlendirir
   - 🔄 **UX Analiz Ajanı**: Kullanıcı akışlarını, etkileşim desenlerini, kullanılabilirliği ve erişilebilirliği değerlendirir
   - 📊 **Pazar Analiz Ajanı**: Pazar içgörüleri, rakip analizi ve konumlandırma önerileri sunar
   
- **Çoklu Analiz Türleri**: Görsel Tasarım, UX ve Pazar Analizi arasından seçim yapın
- **Karşılaştırmalı Analiz**: Karşılaştırmalı içgörüler için rakip tasarımlarını yükleyin
- **Özelleştirilebilir Odak Alanları**: Detaylı analiz için belirli yönleri seçin
- **Bağlam Duyarlı**: Daha ilgili içgörüler için ek bağlam sağlayın
- **Gerçek Zamanlı İşleme**: İlerleme göstergeleriyle anında analiz alın
- **Yapılandırılmış Çıktı**: İyi organize edilmiş, uygulanabilir içgörüler alın

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_design_agent_team

   # Sanal ortam oluşturun ve etkinleştirin (isteğe bağlı)
   python -m venv venv
   source venv/bin/activate  # Windows'ta: venv\Scripts\activate

   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

2. **API Anahtarı Alın**
   - [Google AI Studio](https://aistudio.google.com/apikey)'yu ziyaret edin
   - Bir API anahtarı oluşturun

3. **Uygulamayı Çalıştırın**
   ```bash
   streamlit run design_agent_team.py
   ```

4. **Uygulamayı Kullanın**
   - Kenar çubuğuna Gemini API anahtarınızı girin
   - Tasarım dosyalarını yükleyin (desteklenen formatlar: JPG, JPEG, PNG)
   - Analiz türlerini ve odak alanlarını seçin
   - Gerekirse bağlam ekleyin
   - İçgörüler almak için "Analizi Çalıştır"a tıklayın

## Teknik Altyapı

- **Ön Yüz**: Streamlit
- **AI Modeli**: Google Gemini 2.0
- **Görüntü İşleme**: Pillow
- **Pazar Araştırması**: DuckDuckGo Search API
- **Framework**: Ajan orkestrasyonu için Phidata

## En İyi Sonuçlar İçin İpuçları

- Net, yüksek çözünürlüklü görüntüler yükleyin
- Daha iyi bağlam için birden fazla görünüm/ekran ekleyin
- Karşılaştırmalı analiz için rakip tasarımlarını ekleyin
- Hedef kitleniz hakkında spesifik bağlam sağlayın

