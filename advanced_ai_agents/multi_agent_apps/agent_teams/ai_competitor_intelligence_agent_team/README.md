# 🧲 AI Rakip İstihbarat Ajan Ekibi

AI Rakip İstihbarat Ajan Ekibi, Firecrawl ve Agno'nun AI Ajan çerçevesi ile desteklenen güçlü bir rakip analiz aracıdır. Bu uygulama, işletmelerin rakip web sitelerinden yapılandırılmış veri çıkararak ve AI kullanarak uygulanabilir içgörüler üreterek rakiplerini analiz etmelerine yardımcı olur.

## Özellikler

- **Çoklu Ajan Sistemi**
    - **Firecrawl Ajanı**: Rakip web sitelerini tarama ve özetleme konusunda uzmanlaşmış
    - **Analiz Ajanı**: Detaylı rekabet analiz raporları oluşturur
    - **Karşılaştırma Ajanı**: Rakipler arasında yapılandırılmış karşılaştırmalar oluşturur

- **Rakip Keşfi**:
  - Exa AI ile URL eşleştirme kullanarak benzer şirketleri bulur
  - İş açıklamalarına göre rakipleri keşfeder
  - İlgili rakip URL'lerini otomatik olarak çıkarır

- **Kapsamlı Analiz**:
  - Aşağıdakileri içeren yapılandırılmış analiz raporları sunar:
    - Pazar boşlukları ve fırsatları
    - Rakip zayıflıkları
    - Önerilen özellikler
    - Fiyatlandırma stratejileri
    - Büyüme fırsatları
    - Uygulanabilir öneriler

- **Etkileşimli Analiz**: Kullanıcılar analiz için şirket URL'lerini veya açıklamalarını girebilirler

## Gereksinimler

Uygulama aşağıdaki Python kütüphanelerini gerektirir:

- `agno`
- `exa-py`
- `streamlit`
- `pandas`
- `firecrawl-py`

Ayrıca aşağıdaki API anahtarlarına ihtiyacınız olacak:
- OpenAI
- Firecrawl
- Exa

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için şu adımları izleyin:

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_competitor_intelligence_agent_team
   ```

2. **Bağımlılıkları yükleyin**:
    ```bash
    pip install -r requirements.txt
    ```

3. **API anahtarlarınızı ayarlayın**:
    - OpenAI API anahtarı alın: https://platform.openai.com/api-keys
    - Firecrawl API anahtarı alın: [Firecrawl web sitesi](https://www.firecrawl.dev/app/api-keys)
    - Exa API anahtarı alın: [Exa web sitesi](https://dashboard.exa.ai/api-keys)

4. **Streamlit uygulamasını çalıştırın**:
    ```bash
    streamlit run ai_competitor_analyser.py
    ```

## Kullanım

1. Kenar çubuğuna API anahtarlarınızı girin
2. Şunlardan birini girin:
   - Şirketinizin web sitesi URL'si
   - Şirketinizin açıklaması
3. Üretmek için "Rakipleri Analiz Et"e tıklayın:
   - Rakip karşılaştırma tablosu
   - Detaylı analiz raporu
   - Stratejik öneriler
