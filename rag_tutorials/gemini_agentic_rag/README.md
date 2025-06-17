# 🤔 Gemini Flash Thinking ile Agentic RAG

Gemini 2.0 Flash Thinking modeli, gemini-exp-1206, Qdrant vektör depolama ve Agno (phidata önceki) ajan orkestrasyonu ile oluşturulmuş bir RAG Agentic sistemi. Bu uygulama, kapsamlı yapay zeka destekli yanıtlar sağlamak için akıllı sorgu yeniden yazma, belge işleme ve web arama yedekleme yeteneklerine sahiptir.

## Özellikler

- **Belge İşleme**
  - PDF belge yükleme ve işleme
  - Web sayfası içeriği çıkarma
  - Otomatik metin parçalama ve gömme
  - Qdrant bulutunda vektör depolama

- **Akıllı Sorgulama**
  - Daha iyi erişim için sorgu yeniden yazma
  - RAG tabanlı belge erişimi
  - Eşik filtreleme ile benzerlik araması
  - Otomatik web aramasına geçiş
  - Yanıtlar için kaynak atıfı

- **Gelişmiş Yetenekler**
  - Exa AI web arama entegrasyonu
  - Web araması için özel alan filtreleme
  - Bağlam duyarlı yanıt oluşturma
  - Sohbet geçmişi yönetimi
  - Sorgu yeniden formülasyon ajanı

- **Model Özel Özellikleri**
  - Sohbet ve akıl yürütme için Gemini Thinking 2.0 Flash
  - Vektör gömme için Gemini Embedding modeli
  - Orkestrasyon için Agno Ajan çerçevesi
  - Streamlit tabanlı etkileşimli arayüz

## Ön Koşullar

### 1. Google API Anahtarı
1. [Google AI Studio](https://aistudio.google.com/apikey)'ya gidin
2. Hesabınıza kaydolun veya giriş yapın
3. Yeni bir API anahtarı oluşturun

### 2. Qdrant Bulut Kurulumu
1. [Qdrant Cloud](https://cloud.qdrant.io/)'u ziyaret edin
2. Hesap oluşturun veya giriş yapın
3. Yeni bir küme oluşturun
4. Kimlik bilgilerinizi alın:
   - Qdrant API Anahtarı: API Anahtarları bölümünde bulunur
   - Qdrant URL: Küme URL'niz (format: `https://xxx-xxx.cloud.qdrant.io`)

### 3. Exa AI API Anahtarı (İsteğe Bağlı)
1. [Exa AI](https://exa.ai)'yi ziyaret edin
2. Hesap oluşturun
3. Web arama yetenekleri için bir API anahtarı oluşturun

## Nasıl Çalıştırılır

1. Depoyu klonlayın:
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd rag_tutorials/gemini_agentic_rag
```

2. Bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

3. Uygulamayı çalıştırın:
```bash
streamlit run agentic_rag_gemini.py
```

## Kullanım

1. Kenar çubuğunda API anahtarlarını yapılandırın:
   - Google API anahtarınızı girin
   - Qdrant kimlik bilgilerini ekleyin
   - (İsteğe bağlı) Web araması için Exa AI anahtarını ekleyin

2. Belgeleri yükleyin:
   - PDF'ler için dosya yükleyiciyi kullanın
   - Web içeriği için URL'leri girin

3. Sorular sorun:
   - Sohbet arayüzünde sorgunuzu yazın
   - Yeniden yazılmış sorguları ve kaynakları görüntüleyin
   - İlgili olduğunda web arama sonuçlarını görün

4. Oturumunuzu yönetin:
   - Gerektiğinde sohbet geçmişini temizleyin
   - Web arama alanlarını yapılandırın
   - İşlenen belgeleri izleyin
