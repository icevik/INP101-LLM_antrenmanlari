## 🛒 Bellekli Yapay Zeka Müşteri Destek Ajanı
Bu Streamlit uygulaması, GPT-4o kullanılarak oluşturulan sentetik veriler için yapay zeka destekli bir müşteri destek ajanı uygular. Ajan, OpenAI'nin GPT-4o modelini kullanır ve Mem0 kütüphanesi ile Qdrant vektör deposunu kullanarak geçmiş etkileşimlerin belleğini korur.

### Özellikler

- Yapay zeka müşteri destek ajanı ile etkileşim için sohbet arayüzü
- Müşteri etkileşimlerinin ve profillerinin kalıcı belleği
- Test ve gösterim için sentetik veri oluşturma
- Akıllı yanıtlar için OpenAI'nin GPT-4o modelini kullanır

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_customer_support_agent
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. Qdrant'ın çalıştığından emin olun:
Uygulama, Qdrant'ın localhost:6333 üzerinde çalışmasını bekler. Kurulumunuz farklıysa, koddaki yapılandırmayı ayarlayın.

```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v "$(pwd)/qdrant_storage:/qdrant/storage:z" \
    qdrant/qdrant
```

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run customer_support_agent.py
```
