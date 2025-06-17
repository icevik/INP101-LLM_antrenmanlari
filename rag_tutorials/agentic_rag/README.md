## 🗃️ Web Erişimli AI RAG Ajanı
Bu betik, GPT-4o kullanarak web erişimli bir Retrieval-Augmented Generation (RAG) ajanını sadece 15 satır Python kodu ile nasıl oluşturacağınızı gösterir. Ajan, PDF tabanlı bir bilgi tabanı kullanır ve DuckDuckGo aracılığıyla web'de arama yapabilir.

### Özellikler

- GPT-4o kullanarak bir RAG ajanı oluşturur
- PDF tabanlı bir bilgi tabanı içerir
- Verimli benzerlik araması için LanceDB'yi vektör veritabanı olarak kullanır
- DuckDuckGo aracılığıyla web arama özelliği içerir
- Kolay etkileşim için bir oyun alanı arayüzü sağlar

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/agentic_rag
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. OpenAI API Anahtarınızı alın

- [OpenAI hesabı](https://platform.openai.com/) oluşturun (veya tercih ettiğiniz LLM sağlayıcısı) ve API anahtarınızı alın.
- OpenAI API anahtarınızı bir ortam değişkeni olarak ayarlayın:
```bash
export OPENAI_API_KEY='your-api-key-here'
```

4. AI RAG Ajanını çalıştırın
```bash
python3 rag_agent.py
```
5. Web tarayıcınızı açın ve konsol çıktısında belirtilen URL'ye giderek oyun alanı arayüzü üzerinden RAG ajanı ile etkileşime geçin.

### Nasıl Çalışır?

1. **Bilgi Tabanı Oluşturma:** Betik, çevrimiçi olarak barındırılan bir PDF dosyasından bir bilgi tabanı oluşturur.
2. **Vektör Veritabanı Kurulumu:** Verimli benzerlik araması için LanceDB vektör veritabanı olarak kullanılır.
3. **Ajan Yapılandırması:** PDF bilgi tabanı ve DuckDuckGo arama aracı ile GPT-4o'yu temel model olarak kullanan bir AI ajanı oluşturulur.
4. **Oyun Alanı Kurulumu:** RAG ajanı ile kolay etkileşim için bir oyun alanı arayüzü kurulur.

