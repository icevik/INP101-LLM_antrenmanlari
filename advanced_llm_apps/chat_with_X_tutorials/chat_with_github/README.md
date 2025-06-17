## 💬 GitHub Repo ile Sohbet

Sadece 30 satır Python kodu ile GitHub Repo ile sohbet edebilen LLM uygulaması. Uygulama, belirtilen GitHub deposunun içeriğine dayanarak sorulara doğru cevaplar sağlamak için Retrieval Augmented Generation (RAG) kullanır.

### Özellikler

- GitHub Deposu adını girdi olarak sağlayın
- GitHub deposunun içeriği hakkında sorular sorun
- OpenAI API ve Embedchain kullanarak doğru cevaplar alın

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_llm_apps/chat_with_X_tutorials/chat_with_github
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. GitHub Erişim Tokeninizi alın

- İstenen GitHub deposuna erişmek için gerekli izinlere sahip bir [kişisel erişim tokeni](https://docs.github.com/en/enterprise-server@3.6/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token) oluşturun.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run chat_github.py
```

### Nasıl Çalışır?

- Uygulama, kullanıcıdan OpenAI API anahtarını girmesini ister, bu anahtar OpenAI API'sine yapılan istekleri doğrulamak için kullanılır.

- Embedchain App sınıfının bir örneğini ve sağlanan GitHub Erişim Tokeni ile bir GithubLoader'ı başlatır.

- Kullanıcıdan bir GitHub deposu URL'si girmesi istenir, bu URL daha sonra GithubLoader kullanılarak Embedchain uygulamasının bilgi tabanına eklenir.

- Kullanıcı, metin girişi kullanarak GitHub deposu hakkında sorular sorabilir.

- Bir soru sorulduğunda, uygulama GitHub deposunun içeriğine dayanarak bir cevap oluşturmak için Embedchain uygulamasının sohbet metodunu kullanır.

- Uygulama, oluşturulan cevabı kullanıcıya gösterir.
