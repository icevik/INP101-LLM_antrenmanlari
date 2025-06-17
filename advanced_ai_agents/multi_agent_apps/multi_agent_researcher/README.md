## 📰 Çoklu-Ajan AI Araştırmacı
Bu Streamlit uygulaması, GPT-4o destekli bir AI asistan ekibi kullanarak HackerNews'deki en iyi hikayeleri ve kullanıcıları araştırmanıza olanak tanır.

### Özellikler
- HackerNews'deki en iyi hikayeleri ve kullanıcıları araştırma
- Hikaye ve kullanıcı araştırmasında uzmanlaşmış AI asistan ekibi kullanımı
- Araştırma sorgularınıza dayalı blog yazıları, raporlar ve sosyal medya içeriği oluşturma

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/multi_agent_researcher
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. OpenAI API Anahtarınızı Alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run research_agent.py
```

### Nasıl Çalışır?

- Uygulamayı çalıştırdığınızda, OpenAI API anahtarınızı girmeniz istenecektir. Bu anahtar, OpenAI dil modellerine erişmek için kullanılır.
- Geçerli bir API anahtarı sağladıktan sonra, Assistant sınıfının üç örneği oluşturulur:
    - **story_researcher**: HackerNews hikayelerini araştırmada uzmanlaşmış.
    - **user_researcher**: HackerNews kullanıcılarını araştırmaya ve URL'lerden makaleleri okumaya odaklanmış.
    - **hn_assistant**: Hikaye ve kullanıcı araştırmacılarının araştırma çabalarını koordine eden bir ekip asistanı.

- Sağlanan metin giriş alanına araştırma sorgunuzu girin. Bu, HackerNews hikayeleri veya kullanıcılarıyla ilgili bir konu, anahtar kelime veya belirli bir soru olabilir.
- hn_assistant, sorgunuza göre story_researcher ve user_researcher'a görevleri devrederek araştırma sürecini yönetecektir.
- AI asistanları, sağlanan araçları kullanarak HackerNews'den ilgili bilgileri toplayacak ve GPT-4 dil modelini kullanarak kapsamlı bir yanıt oluşturacaktır.
- Oluşturulan içerik (blog yazısı, rapor veya sosyal medya gönderisi olabilir) incelemeniz ve kullanmanız için uygulamada gösterilecektir.

