## 🧳 Bellekli Yapay Zeka Seyahat Asistanı
Bu Streamlit uygulaması, kullanıcı tercihlerini ve geçmiş etkileşimleri hatırlayan yapay zeka destekli bir seyahat asistanı uygular. Yanıtlar oluşturmak için OpenAI'nin GPT-4o modelini ve konuşma geçmişini korumak için Mem0 ve Qdrant kullanır.

### Özellikler
- Yapay zeka seyahat asistanıyla etkileşim için sohbet tabanlı arayüz
- Kullanıcı tercihlerinin ve geçmiş konuşmaların kalıcı belleği
- Akıllı yanıtlar için OpenAI'nin GPT-4o modelini kullanır
- Mem0 ve Qdrant kullanarak bellek depolama ve geri çağırma uygular
- Kullanıcıya özel konuşma geçmişi ve bellek görüntüleme

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/ai_travel_agent_memory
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
    -v $(pwd)/qdrant_storage:/qdrant/storage:z \
    qdrant/qdrant
```

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run travel_agent_memory.py
```
