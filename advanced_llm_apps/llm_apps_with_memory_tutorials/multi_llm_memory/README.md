## 🧠 Paylaşımlı Bellekli Çoklu-LLM Uygulaması
Bu Streamlit uygulaması, kullanıcıların farklı dil modelleriyle etkileşime girebilmesini ve oturumlar arasında konuşma geçmişini ve bağlamı koruyabilmesini sağlayan, paylaşımlı bellek katmanına sahip çoklu-LLM sistemini göstermektedir.

### Özellikler

- Birden fazla LLM desteği:
    - OpenAI'nin GPT-4
    - Anthropic'in Claude 3.5 Sonnet

- Qdrant vektör deposu kullanarak kalıcı bellek
- Kullanıcıya özel konuşma geçmişi
- Bağlamsal yanıtlar için bellek geri çağırma
- LLM seçimi ile kullanıcı dostu arayüz

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/multi_llm_memory
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. Qdrant'ın çalıştığından emin olun:
Uygulama, Qdrant'ın localhost:6333 üzerinde çalışmasını bekler. Kurulumunuz farklıysa, koddaki yapılandırmayı ayarlayın.

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run multi_llm_memory.py
```