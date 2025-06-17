# 🎮 Ajan X vs Ajan O: Tic-Tac-Toe Oyunu

Agno Agent Framework ve Streamlit UI üzerine inşa edilmiş, farklı dil modelleriyle güçlendirilmiş iki yapay zeka ajanının birbirine karşı yarıştığı interaktif bir Tic-Tac-Toe oyunu.

Bu örnek, yapay zeka ajanlarının birbirine karşı yarıştığı interaktif bir Tic Tac Toe oyununun nasıl oluşturulacağını gösterir. Uygulama şunları göstermektedir:
- Sıra tabanlı bir oyunda birden fazla yapay zeka ajanını koordine etme
- Farklı oyuncular için farklı dil modelleri kullanma
- Streamlit ile interaktif bir web arayüzü oluşturma
- Oyun durumu ve hamle doğrulama işlemlerini yönetme
- Gerçek zamanlı oyun ilerlemesi ve hamle geçmişini görüntüleme

## Özellikler
- Çoklu yapay zeka modeli desteği (GPT-4, Claude, Gemini, vb.)
- Gerçek zamanlı oyun görselleştirmesi
- Tahta durumlarıyla hamle geçmişi takibi
- İnteraktif oyuncu seçimi
- Oyun durumu yönetimi
- Hamle doğrulama ve koordinasyon

## Nasıl Çalıştırılır?

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd ai_agent_tutorials/ai_tic_tac_toe_agent

   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

### 2. Bağımlılıkları yükleyin

```shell
pip install -r requirements.txt
```

### 3. API Anahtarlarını Dışa Aktarın

Oyun birden fazla yapay zeka modelini destekler. Kullanmak istediğiniz modeller için API anahtarlarını dışa aktarın:

```shell
# OpenAI modelleri için gerekli
export OPENAI_API_KEY=***

# İsteğe bağlı - ek modeller için
export ANTHROPIC_API_KEY=***  # Claude modelleri için
export GOOGLE_API_KEY=***     # Gemini modelleri için
export GROQ_API_KEY=***       # Groq modelleri için
```

### 4. Oyunu Çalıştırın

```shell
streamlit run app.py
```

- Oyun arayüzünü görüntülemek için [localhost:8501](http://localhost:8501) adresini açın

## Nasıl Çalışır?

Oyun üç ajandan oluşur:

1. **Ana Ajan (Hakem)**
   - Oyunu koordine eder
   - Hamleleri doğrular
   - Oyun durumunu korur
   - Oyun sonucunu belirler

2. **İki Oyuncu Ajanı**
   - Stratejik hamleler yapar
   - Tahta durumunu analiz eder
   - Oyun kurallarına uyar
   - Rakip hamlelerine yanıt verir

## Kullanılabilir Modeller

Oyun çeşitli yapay zeka modellerini destekler:
- GPT-4 (OpenAI)
- GPT-3-mini (OpenAI)
- Gemini (Google)
- Llama 3 (Groq)
- Claude (Anthropic)

## Oyun Özellikleri

1. **İnteraktif Tahta**
   - Gerçek zamanlı güncellemeler
   - Görsel hamle takibi
   - Net oyun durumu gösterimi

2. **Hamle Geçmişi**
   - Detaylı hamle takibi
   - Tahta durumu görselleştirmesi
   - Oyuncu aksiyon zaman çizelgesi

3. **Oyun Kontrolleri**
   - Oyunu Başlat/Duraklat
   - Tahtayı sıfırla
   - Yapay zeka modellerini seç
   - Oyun geçmişini görüntüle

4. **Performans Analizi**
   - Hamle zamanlaması
   - Strateji takibi
   - Oyun istatistikleri
