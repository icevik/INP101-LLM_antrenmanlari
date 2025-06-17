## 📰 Çoklu-ajan AI haber asistanı
Bu Streamlit uygulaması, haber makalelerini aramak, sentezlemek ve özetlemek için özelleştirilmiş çoklu AI ajanları kullanan gelişmiş bir haber işleme hattı uygular. Kapsamlı haber analizi sağlamak için Ollama üzerinden Llama 3.2 modelini ve DuckDuckGo aramasını kullanır.


### Özellikler
- Özelleştirilmiş rollere sahip çoklu-ajan mimarisi:
    - Haber Arayıcı: Güncel haber makalelerini bulur
    - Haber Sentezleyici: Bilgileri analiz eder ve birleştirir
    - Haber Özetleyici: Özlü, profesyonel özetler oluşturur

- DuckDuckGo kullanarak gerçek zamanlı haber araması
- AP/Reuters tarzı özet oluşturma
- Kullanıcı dostu Streamlit arayüzü


### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/your-username/ai-news-processor.git
cd awesome-llm-apps/ai_agent_tutorials/local_news_agent_openai_swarm
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. Ollama kullanarak Llama 3.2'yi çekin ve çalıştırın:

```bash
# Modeli çekin
ollama pull llama3.2

# Kurulumu doğrulayın
ollama list

# Modeli çalıştırın (isteğe bağlı test)
ollama run llama3.2
```

4. Yapılandırmalarınızla bir .env dosyası oluşturun:
```bash
OPENAI_BASE_URL=http://localhost:11434/v1
OPENAI_API_KEY=fake-key 
```
5. Streamlit uygulamasını çalıştırın
```bash
streamlit run news_agent.py
```