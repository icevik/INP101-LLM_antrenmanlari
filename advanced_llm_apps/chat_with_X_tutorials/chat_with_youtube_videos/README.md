## 📽️ YouTube Videolarıyla Sohbet

OpenAI'nin gpt-4o, mem0/embedchain bellek ve youtube-transcript-api kullanarak YouTube Videolarıyla sohbet edebilen RAG destekli LLM uygulaması. Uygulama, yüklenen videonun içeriğine dayalı olarak sorulara doğru cevaplar sağlamak için Retrieval Augmented Generation (RAG) kullanır.

### Özellikler

- YouTube video URL'si girin
- Videonun içeriği hakkında sorular sorun
- RAG ve seçilen LLM kullanarak doğru cevaplar alın

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/chat_with_X_tutorials/chat_with_youtube_videos
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run chat_youtube.py
```
