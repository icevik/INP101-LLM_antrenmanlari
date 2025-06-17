# 🧐 Akıllı RAG ile Akıl Yürütme
Agno, Claude ve OpenAI kullanarak bir AI ajanının adım adım akıl yürütme sürecini gösteren gelişmiş bir RAG sistemi. Bu uygulama, kullanıcıların belge yüklemesine, web kaynakları eklemesine, soru sormasına ve ajanın düşünce sürecini gerçek zamanlı olarak gözlemlemesine olanak tanır.


## Özellikler

1. Etkileşimli Bilgi Tabanı Yönetimi
- Bilgi tabanını genişletmek için belge yükleme
- Web içeriği için dinamik olarak URL ekleme
- LanceDB kullanarak kalıcı vektör veritabanı depolama


2. Şeffaf Akıl Yürütme Süreci
- Ajanın düşünce adımlarının gerçek zamanlı gösterimi
- Akıl yürütme ve nihai cevabın yan yana görünümü
- RAG sürecinin net görünürlüğü


3. Gelişmiş RAG Yetenekleri
- Anlamsal eşleştirme için OpenAI gömme modeli ile vektör arama
- Kaynak atıfları ile alıntılar


## Ajan Yapılandırması

- Dil işleme için Claude 3.5 Sonnet
- Vektör arama için OpenAI gömme modeli
- Adım adım analiz için Akıl Yürütme Araçları
- Özelleştirilebilir ajan talimatları

## Ön Koşullar

Aşağıdaki API anahtarlarına ihtiyacınız olacak:

1. Anthropic API Anahtarı

- console.anthropic.com adresinden kayıt olun
- API Anahtarları bölümüne gidin
- Yeni bir API anahtarı oluşturun

2. OpenAI API Anahtarı

- platform.openai.com adresinden kayıt olun
- API Anahtarları bölümüne gidin
- Yeni bir API anahtarı oluşturun

## Nasıl Çalıştırılır

1. **Depoyu Klonlayın**:
    ```bash
    git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
    cd rag_tutorials/agentic_rag_with_reasoning
    ```

2. **Bağımlılıkları Yükleyin**:
    ```bash
    pip install -r requirements.txt
    ```

3. **Uygulamayı Çalıştırın:**
    ```bash
    streamlit run rag_reasoning_agent.py
    ```

4. **API Anahtarlarını Yapılandırın:**

- İlk alana Anthropic API anahtarınızı girin
- İkinci alana OpenAI API anahtarınızı girin
- Uygulamanın çalışması için her iki anahtar da gereklidir


5. **Uygulamayı Kullanın:**

- Bilgi Kaynakları Ekleyin: Bilgi tabanınıza URL eklemek için kenar çubuğunu kullanın
- Soru Sorun: Ana giriş alanına sorgularınızı girin
- Akıl Yürütmeyi Görüntüleyin: Ajanın düşünce sürecinin gerçek zamanlı olarak gelişimini izleyin
- Cevaplar Alın: Kaynak alıntıları ile kapsamlı yanıtlar alın

## Nasıl Çalışır

Uygulama, gelişmiş bir RAG işlem hattı kullanır:

### Bilgi Tabanı Kurulumu
- Belgeler WebBaseLoader kullanılarak URL'lerden yüklenir
- Metin, OpenAI'nin gömme modeli kullanılarak parçalanır ve gömülür
- Vektörler verimli erişim için LanceDB'de saklanır
- Vektör arama, ilgili bilgiler için anlamsal eşleştirmeyi sağlar

### Ajan İşleme
- Kullanıcı sorguları ajanın akıl yürütme sürecini tetikler
- Akıl Yürütme Araçları ajanın adım adım düşünmesine yardımcı olur
- Ajan bilgi tabanında ilgili bilgileri arar
- Claude 4 Sonnet, alıntılarla kapsamlı cevaplar üretir

### UI Akışı
- API anahtarlarını girin → Bilgi kaynakları ekleyin → Soru sorun
- Akıl yürütme süreci ve cevap üretimi yan yana gösterilir
- Şeffaflık ve doğrulama için kaynaklar alıntılanır