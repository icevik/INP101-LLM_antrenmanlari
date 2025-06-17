# Cohere ⌘R ile RAG Ajanı

Cohere'in yeni Command-r7b-12-2024 modeli, vektör depolama için Qdrant, RAG için Langchain ve orkestrasyon için LangGraph kullanılarak oluşturulmuş bir RAG Ajanik sistem. Bu uygulama, kullanıcıların belge yüklemesine, belgeler hakkında soru sormasına ve gerektiğinde web aramasına geri dönen yapay zeka destekli yanıtlar almasına olanak tanır.

## Özellikler

- **Belge İşleme**
  - PDF belge yükleme ve işleme
  - Otomatik metin parçalama ve gömme
  - Qdrant bulutunda vektör depolama

- **Akıllı Sorgulama**
  - RAG tabanlı belge alımı
  - Eşik filtreleme ile benzerlik araması
  - İlgili belge bulunamadığında otomatik web aramasına geçiş
  - Yanıtlar için kaynak atıfı

- **Gelişmiş Özellikler**
  - DuckDuckGo web araması entegrasyonu
  - Web araştırması için LangGraph ajanı
  - Bağlam duyarlı yanıt oluşturma
  - Uzun yanıt özetleme

- **Model Özel Özellikleri**
  - Sohbet ve RAG için Command-r7b-12-2024 modeli
  - Gömme için cohere embed-english-v3.0 modeli
  - langgraph'dan create_react_agent fonksiyonu
  - Web araması için DuckDuckGoSearchRun aracı

## Ön Koşullar

### 1. Cohere API Anahtarı
1. [Cohere Platform](https://dashboard.cohere.ai/api-keys) adresine gidin
2. Hesap oluşturun veya giriş yapın
3. API Anahtarları bölümüne gidin
4. Yeni bir API anahtarı oluşturun

### 2. Qdrant Bulut Kurulumu
1. [Qdrant Cloud](https://cloud.qdrant.io/) adresini ziyaret edin
2. Hesap oluşturun veya giriş yapın
3. Yeni bir küme oluşturun
4. Kimlik bilgilerinizi alın:
   - Qdrant API Anahtarı: API Anahtarları bölümünde bulunur
   - Qdrant URL: Küme URL'niz (format: `https://xxx-xxx.aws.cloud.qdrant.io`)

## Çalıştırma

1. Depoyu klonlayın:
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd rag_tutorials/rag_agent_cohere
```

2. Bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

3. Uygulamayı çalıştırın:
```bash
streamlit run rag_agent_cohere.py
```


