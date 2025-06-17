## 📝 AI Toplantı Hazırlık Ajanı
Bu Streamlit uygulaması, kapsamlı toplantı hazırlık materyalleri oluşturmak için birden fazla AI ajanını kullanır. Bağlam analizi, endüstri içgörüleri, toplantı stratejileri ve yönetici brifingleri oluşturmak için OpenAI'nin GPT-4, Anthropic'in Claude ve web aramaları için Serper API'sini kullanır.

### Özellikler

- Kapsamlı toplantı hazırlığı için çoklu ajan AI sistemi
- OpenAI'nin GPT-4 ve Anthropic'in Claude modellerini kullanır
- Serper API kullanarak web arama yeteneği
- Detaylı bağlam analizi, endüstri içgörüleri, toplantı stratejileri ve yönetici brifingleri oluşturur

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_meeting_agent
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. Anthropic API Anahtarınızı Alın

- [Anthropic hesabı](https://console.anthropic.com) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

4. SerpAPI Anahtarınızı Alın

- [Serper API hesabı](https://serper.dev/) oluşturun ve API anahtarınızı alın.

5. OpenAI API Anahtarınızı Alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.

6. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run meeting_agent.py
```