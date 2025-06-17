## 🦙 Llama 3.2 ile Yerel RAG Ajanı
Bu uygulama, Qdrant'ı vektör veritabanı olarak kullanarak Ollama üzerinden Llama 3.2 ile bir Retrieval-Augmented Generation (RAG) sistemi uygular.

### Özellikler
- Tamamen yerel RAG uygulaması
- Ollama üzerinden Llama 3.2 ile desteklenir
- Qdrant ile vektör araması
- İnteraktif oyun alanı arayüzü
- Harici API bağımlılıkları yok

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
```

2. Gerekli bağımlılıkları yükleyin:

```bash
cd awesome-llm-apps/rag_tutorials/local_rag_agent
pip install -r requirements.txt
```

3. [Qdrant](https://qdrant.tech/) vektör veritabanını yerel olarak yükleyin ve başlatın

```bash
docker pull qdrant/qdrant
docker run -p 6333:6333 qdrant/qdrant
```

4. [Ollama](https://ollama.com/download)'yı yükleyin ve LLM için Llama 3.2'yi ve OllamaEmbedder için OpenHermes'i çekin
```bash
ollama pull llama3.2
ollama pull openhermes
```

4. AI RAG Ajanını çalıştırın 
```bash
python local_rag_agent.py
```

5. Web tarayıcınızı açın ve konsol çıktısında belirtilen URL'ye giderek oyun alanı arayüzü üzerinden RAG ajanıyla etkileşime geçin.


