# OpenAI Agents SDK ve Firecrawl ile Derin Araştırma Ajanı

Herhangi bir konu ve soru hakkında kapsamlı web araştırması yapabilen, OpenAI'nin Agents SDK'sını ve Firecrawl'ın derin araştırma yeteneklerini kullanan güçlü bir araştırma asistanı.

## Özellikler

- **Derin Web Araştırması**: Web'i otomatik olarak arar, içerik çıkarır ve bulguları sentezler
- **Gelişmiş Analiz**: OpenAI'nin Agents SDK'sını kullanarak araştırma bulgularını ek bağlam ve içgörülerle genişletir
- **Etkileşimli Arayüz**: Kolay etkileşim için temiz Streamlit arayüzü
- **İndirilebilir Raporlar**: Araştırma bulgularını markdown dosyaları olarak dışa aktarır

## Nasıl Çalışır

1. **Girdi Aşaması**: Kullanıcı bir araştırma konusu ve API kimlik bilgilerini sağlar
2. **Araştırma Aşaması**: Araç, web'i aramak ve ilgili bilgileri çıkarmak için Firecrawl'ı kullanır
3. **Analiz Aşaması**: Bulgulara dayalı olarak ilk araştırma raporu oluşturulur
4. **Geliştirme Aşaması**: İkinci bir ajan, ilk raporu derinlik ve bağlam ekleyerek genişletir
5. **Çıktı Aşaması**: Geliştirilmiş rapor kullanıcıya sunulur ve indirilebilir

## Gereksinimler

- Python 3.8+
- OpenAI API anahtarı
- Firecrawl API anahtarı
- Gerekli Python paketleri (`requirements.txt` dosyasına bakın)

## Kurulum

1. Bu depoyu klonlayın:
   ```bash
   git clone  https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_deep_research_agent
   ```

2. Gerekli paketleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

## Kullanım

1. Streamlit uygulamasını çalıştırın:
   ```bash
   streamlit run deep_research_openai.py
   ```

2. Kenar çubuğunda API anahtarlarınızı girin:
   - OpenAI API anahtarı
   - Firecrawl API anahtarı

3. Ana giriş alanına araştırma konunuzu girin

4. "Araştırmayı Başlat"a tıklayın ve işlemin tamamlanmasını bekleyin

5. Geliştirilmiş araştırma raporunuzu görüntüleyin ve indirin

## Örnek Araştırma Konuları

- "Kuantum bilgisayarlardaki son gelişmeler"
- "İklim değişikliğinin deniz ekosistemlerine etkisi"
- "Yenilenebilir enerji depolamadaki ilerlemeler"
- "Yapay zekada etik hususlar"
- "Uzaktan çalışma teknolojilerindeki yeni trendler"

## Teknik Detaylar

Uygulama iki özel ajan kullanır:

1. **Araştırma Ajanı**: Birden fazla web kaynağından kapsamlı bilgi toplamak için Firecrawl'ın derin araştırma endpoint'ini kullanır.

2. **Genişletme Ajanı**: İlk araştırmayı detaylı açıklamalar, örnekler, vaka çalışmaları ve pratik etkiler ekleyerek geliştirir.

Firecrawl derin araştırma aracı, konunun kapsamlı bir şekilde ele alınmasını sağlamak için web aramaları, içerik çıkarma ve analiz işlemlerinin birden fazla iterasyonunu gerçekleştirir.

