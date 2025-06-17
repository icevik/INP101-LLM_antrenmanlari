## 🧠 Bellekli LLM Uygulaması
Bu Streamlit uygulaması, OpenAI'nin GPT-4o modelini kullanan ve kalıcı bellek özelliğine sahip bir yapay zeka sohbet robotudur. Kullanıcıların, birden fazla etkileşimde bağlamı koruyarak yapay zeka ile sohbet etmelerine olanak tanır.

### Özellikler

- Yanıtlar oluşturmak için OpenAI'nin GPT-4o modelini kullanır
- Mem0 ve Qdrant vektör deposu kullanarak kalıcı bellek uygular
- Kullanıcıların konuşma geçmişlerini görüntülemelerine olanak tanır
- Streamlit ile kullanıcı dostu bir arayüz sağlar


### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/llm_app_personalized_memory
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
streamlit run llm_app_memory.py
```
