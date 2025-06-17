## 🧠 Llama 3.1 ile Kişisel Bellekli Yerel ChatGPT
Bu Streamlit uygulaması, Llama 3.1 kullanarak her kullanıcı için kişiselleştirilmiş bellek depolama özelliğine sahip tamamen yerel bir ChatGPT deneyimi sunar. Dil modeli, gömme (embedding) ve vektör deposu dahil tüm bileşenler harici API anahtarları gerektirmeden yerel olarak çalışır.

### Özellikler
- Harici API bağımlılığı olmayan tamamen yerel uygulama
- Ollama üzerinden Llama 3.1 ile desteklenir
- Her kullanıcı için kişisel bellek alanı
- Nomic Embed kullanarak yerel gömme oluşturma
- Qdrant ile vektör depolama

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/llm_apps_with_memory_tutorials/local_chatgpt_with_memory
```

2. Gerekli bağımlılıkları yükleyin:

```bash
cd awesome-llm-apps/rag_tutorials/local_rag_agent
pip install -r requirements.txt
```

3. [Qdrant](https://qdrant.tech/documentation/guides/installation/) vektör veritabanını yerel olarak yükleyin ve başlatın

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. [Ollama](https://ollama.com/download)'yı yükleyin ve Llama 3.1'i çekin
```bash
ollama pull llama3.1
```

5. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run local_chatgpt_memory.py
```