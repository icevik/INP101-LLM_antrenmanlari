## 📨 Gmail Gelen Kutusu ile Sohbet

Sadece 30 satır Python kodu ile Gmail ile sohbet edebilen RAG destekli LLM uygulaması. Uygulama, Gmail Gelen Kutunuzun içeriğine dayalı sorulara doğru yanıtlar vermek için Retrieval Augmented Generation (RAG) kullanır.

### Özellikler

- Gmail Gelen Kutunuza bağlanın
- E-postalarınızın içeriği hakkında sorular sorun
- RAG ve seçilen LLM kullanarak doğru yanıtlar alın

### Kurulum

1. Depoyu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_llm_apps/chat_with_X_tutorials/chat_with_gmail
```

2. Gerekli bağımlılıkları yükleyin

```bash
pip install -r requirements.txt
```

3. Google Cloud projenizi oluşturun ve Gmail API'sini etkinleştirin:

- [Google Cloud Console](https://console.cloud.google.com/)'a gidin ve yeni bir proje oluşturun.
- "APIs & Services > OAuth consent screen" bölümüne gidin ve OAuth onay ekranını yapılandırın.
- Gerekli uygulama bilgilerini sağlayarak OAuth onay ekranını yayınlayın.
- Gmail API'sini etkinleştirin ve OAuth istemci kimliği kimlik bilgileri oluşturun.
- Kimlik bilgilerini JSON formatında indirin ve çalışma dizininizde `credentials.json` olarak kaydedin.

4. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

5. Streamlit Uygulamasını Çalıştırın

```bash
streamlit run chat_gmail.py
```


