# OpenAI Araştırma Ajanı
OpenAI'nin Ajanlar SDK'sı ve Streamlit ile oluşturulmuş çoklu-ajan araştırma uygulaması. Bu uygulama, kullanıcıların birden fazla özelleştirilmiş yapay zeka ajanı kullanarak herhangi bir konuda kapsamlı araştırma yapmasını sağlar.

### Özellikler

- Çoklu-Ajan Mimarisi:
    - Triage Ajanı: Araştırma yaklaşımını planlar ve iş akışını koordine eder
    - Araştırma Ajanı: Web'de arama yapar ve ilgili bilgileri toplar
    - Editör Ajanı: Toplanan bilgileri kaynak gösterimiyle birlikte kapsamlı bir rapora dönüştürür

- Otomatik Bilgi Toplama: Araştırmadan önemli bilgileri kaynak gösterimiyle birlikte yakalar
- Yapılandırılmış Rapor Oluşturma: Başlıklar, özetler ve kaynak alıntıları içeren iyi organize edilmiş raporlar oluşturur
- Etkileşimli Arayüz: Araştırma konusu girişi ve sonuçları görüntüleme için Streamlit ile oluşturulmuş
- İzleme ve Denetleme: Tüm araştırma iş akışı için entegre izleme

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/ai_agent_tutorials/openai_researcher_agent
```

2. Gerekli bağımlılıkları yükleyin:

```bash
cd awesome-llm-apps/ai_agent_tutorials/openai_researcher_agent
pip install -r requirements.txt
```

3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun ve API anahtarınızı alın.
- OPENAI_API_KEY ortam değişkeninizi ayarlayın.
```bash
export OPENAI_API_KEY='your-api-key-here'
```

4. Yapay Zeka Ajanlarını Çalıştırın
```bash
streamlit run openai_researcher_agent.py
```

Ardından tarayıcınızı açın ve terminalde gösterilen URL'ye gidin (genellikle http://localhost:8501).

### Araştırma Süreci:
- Yan menüde bir araştırma konusu girin veya verilen örneklerden birini seçin
- Süreci başlatmak için "Araştırmayı Başlat"a tıklayın
- "Araştırma Süreci" sekmesinde süreci gerçek zamanlı olarak izleyin
- Tamamlandığında, oluşturulan raporu görüntülemek ve indirmek için "Rapor" sekmesine geçin