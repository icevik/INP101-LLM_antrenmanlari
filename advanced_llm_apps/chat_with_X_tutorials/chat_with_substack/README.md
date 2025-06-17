## 📝 Substack Bülteni ile Sohbet
OpenAI API ve Embedchain kütüphanesini kullanarak bir Substack bülteni ile sohbet etmenizi sağlayan Streamlit uygulaması. Bu uygulama, belirtilen Substack bülteninin içeriğine dayanarak sorulara doğru cevaplar vermek için GPT-4'ü kullanır.

## Özellikler
- Substack blog URL'si girin
- Substack bülteninin içeriği hakkında sorular sorun
- OpenAI API ve Embedchain kullanarak doğru cevaplar alın

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/chat_with_X_tutorials/chat_with_substack
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run chat_substack.py
```