## 📚 Bellekli AI Araştırma Ajanı
Bu Streamlit uygulaması, kullanıcı ilgi alanlarını ve geçmiş etkileşimleri hatırlayan, arXiv üzerinde akademik makaleler aramaya yardımcı olan yapay zeka destekli bir araştırma asistanı uygular. Arama sonuçlarını işlemek için OpenAI'nin GPT-4o-mini modelini, web taraması için MultiOn'u ve kullanıcı bağlamını korumak için Mem0 ve Qdrant'ı kullanır.

### Özellikler

- arXiv makalelerini sorgulamak için arama arayüzü
- Geliştirilmiş okunabilirlik için yapay zeka destekli arama sonuçları işleme
- Kullanıcı ilgi alanlarının ve geçmiş aramaların kalıcı belleği
- Akıllı işleme için OpenAI'nin GPT-4o-mini modelini kullanır
- Mem0 ve Qdrant kullanarak bellek depolama ve geri getirme uygular

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/ai_arxiv_agent_memory
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. Qdrant'ın çalıştığından emin olun:
Uygulama, Qdrant'ın localhost:6333 üzerinde çalışmasını bekler. Kurulumunuz farklıysa koddaki yapılandırmayı ayarlayın.

```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage:z \
    qdrant/qdrant
```

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run ai_arxiv_agent_memory.py
```
