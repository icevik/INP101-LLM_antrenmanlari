## 💻 Yerel Llama-3.1 ile RAG
Bu Streamlit uygulaması, yerel Llama-3.1 ve Retrieval Augmented Generation (RAG) kullanarak herhangi bir web sayfasıyla sohbet etmenizi sağlar. Bu uygulama tamamen bilgisayarınızda çalışır, bu sayede %100 ücretsizdir ve internet bağlantısına ihtiyaç duymaz.

### Özellikler
- Web sayfası URL'si girin
- Web sayfasının içeriği hakkında sorular sorun
- Bilgisayarınızda yerel olarak çalışan Llama-3.1 modeli ve RAG kullanarak doğru cevaplar alın

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/llama3.1_local_rag
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run llama3.1_local_rag.py
```

### Nasıl Çalışır?

- Uygulama, WebBaseLoader kullanarak web sayfası verilerini yükler ve RecursiveCharacterTextSplitter kullanarak parçalara ayırır.
- Ollama embeddings ve Chroma kullanarak bir vektör deposu oluşturur.
- Uygulama, kullanıcının sorusuna göre ilgili belgeleri alan bir RAG (Retrieval-Augmented Generation) zinciri kurar.
- Llama-3.1 modeli, alınan bağlamı kullanarak bir cevap oluşturmak için çağrılır.
- Uygulama, kullanıcının sorusuna cevabı gösterir.

