# 🐋 Deepseek Yerel RAG Akıl Yürütme Ajanı

Yerel Deepseek modellerini RAG yetenekleriyle birleştiren güçlü bir akıl yürütme ajanı. Deepseek (Ollama üzerinden), gömme işlemleri için Snowflake, vektör depolama için Qdrant ve ajan orkestrasyonu için Agno kullanılarak geliştirilen bu uygulama, hem basit yerel sohbet hem de kapsamlı belge işleme ve web arama yetenekleriyle gelişmiş RAG-destekli etkileşimler sunar.

## Özellikler

- **Çift Çalışma Modu**
  - Yerel Sohbet Modu: Deepseek ile doğrudan yerel etkileşim
  - RAG Modu: Belge bağlamı ve web arama entegrasyonu ile gelişmiş akıl yürütme - llama3.2

- **Belge İşleme** (RAG Modu)
  - PDF belge yükleme ve işleme
  - Web sayfası içeriği çıkarma
  - Otomatik metin parçalama ve gömme
  - Qdrant bulutunda vektör depolama

- **Akıllı Sorgulama** (RAG Modu)
  - RAG tabanlı belge alımı
  - Eşik filtreleme ile benzerlik araması
  - Otomatik web aramasına geri dönüş
  - Cevaplar için kaynak atıfı

- **Gelişmiş Yetenekler**
  - Exa AI web arama entegrasyonu
  - Web araması için özel alan filtreleme
  - Bağlam-duyarlı yanıt üretimi
  - Sohbet geçmişi yönetimi
  - Düşünme süreci görselleştirme

- **Model Özel Özellikleri**
  - Esnek model seçimi:
    - Deepseek r1 1.5b (daha hafif, çoğu dizüstü bilgisayar için uygun)
    - Deepseek r1 7b (daha yetenekli, daha iyi donanım gerektirir)
  - Vektör gömme işlemleri için Snowflake Arctic Gömme modeli (SOTA)
  - Orkestrasyon için Agno Ajan çerçevesi
  - Streamlit tabanlı etkileşimli arayüz

## Ön Koşullar

### 1. Ollama Kurulumu
1. [Ollama](https://ollama.ai)'yı yükleyin
2. Deepseek r1 model(ler)ini çekin:
```bash
# Daha hafif model için
ollama pull deepseek-r1:1.5b

# Daha yetenekli model için (donanımınız destekliyorsa)
ollama pull deepseek-r1:7b

ollama pull snowflake-arctic-embed
ollama pull llama3.2
```

### 2. Qdrant Bulut Kurulumu (RAG Modu için)
1. [Qdrant Bulut](https://cloud.qdrant.io/)'u ziyaret edin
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
cd rag_tutorials/deepseek_local_rag_agent
```

2. Bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

3. Uygulamayı çalıştırın:
```bash
streamlit run deepseek_rag_agent.py
```

