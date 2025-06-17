# 👀 Hibrit Arama ile RAG Uygulaması

Belge S&C uygulaması, kapsamlı yanıtlar sağlamak için Hibrit Arama (RAG) ve Claude'un gelişmiş dil yeteneklerini kullanır. Güçlü belge işleme ve alımı için RAGLite ve sezgisel bir sohbet arayüzü için Streamlit ile oluşturulmuş bu sistem, Claude'un genel zekâsıyla belgeye özgü bilgiyi sorunsuz bir şekilde birleştirerek doğru ve bağlamsal yanıtlar sunar.

## Özellikler

- **Hibrit Arama Soru Cevaplama**
    - Belgeye özgü sorgular için RAG tabanlı yanıtlar
    - Genel bilgi soruları için Claude'a geri dönüş

- **Belge İşleme**:
  - PDF belge yükleme ve işleme
  - Otomatik metin parçalama ve gömme
  - Anlamsal ve anahtar kelime eşleştirmeyi birleştiren hibrit arama
  - Daha iyi bağlam seçimi için yeniden sıralama

- **Çoklu Model Entegrasyonu**:
  - Metin oluşturma için Claude - Claude 3 Opus ile test edildi
  - Gömme için OpenAI - text-embedding-3-large ile test edildi
  - Yeniden sıralama için Cohere - Cohere 3.5 reranker ile test edildi

## Ön Koşullar

Aşağıdaki API anahtarlarına ve veritabanı kurulumuna ihtiyacınız olacak:

1. **Veritabanı**: [Neon](https://neon.tech) adresinde ücretsiz bir PostgreSQL veritabanı oluşturun:
   - Neon'da kaydolun/giriş yapın
   - Yeni bir proje oluşturun
   - Bağlantı dizesini kopyalayın (şuna benzer: `postgresql://user:pass@ep-xyz.region.aws.neon.tech/dbname`)

2. **API Anahtarları**:
   - Gömme için [OpenAI API anahtarı](https://platform.openai.com/api-keys)
   - Claude için [Anthropic API anahtarı](https://console.anthropic.com/settings/keys)
   - Yeniden sıralama için [Cohere API anahtarı](https://dashboard.cohere.com/api-keys)

## Nasıl Başlanır?

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/rag_tutorials/hybrid_search_rag
   ```

2. **Bağımlılıkları Yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

3. **spaCy Modelini Yükleyin**:
   ```bash
   pip install https://github.com/explosion/spacy-models/releases/download/xx_sent_ud_sm-3.7.0/xx_sent_ud_sm-3.7.0-py3-none-any.whl
   ```

4. **Uygulamayı Çalıştırın**:
   ```bash
   streamlit run main.py
   ```

## Kullanım

1. Uygulamayı başlatın
2. Kenar çubuğunda API anahtarlarınızı girin:
   - OpenAI API anahtarı
   - Anthropic API anahtarı
   - Cohere API anahtarı
   - Veritabanı URL'si (isteğe bağlı, varsayılan olarak SQLite)
3. "Yapılandırmayı Kaydet"e tıklayın
4. PDF belgeleri yükleyin
5. Soru sormaya başlayın!
   - Belgeye özgü sorular RAG kullanacak
   - Genel sorular doğrudan Claude'u kullanacak

## Veritabanı Seçenekleri

Uygulama birden fazla veritabanı arka ucu destekler:

- **PostgreSQL** (Önerilen):
  - [Neon](https://neon.tech) adresinde ücretsiz sunucusuz bir PostgreSQL veritabanı oluşturun
  - Anında sağlama ve sıfıra ölçeklendirme özelliği elde edin
  - Bağlantı dizesi formatı: `postgresql://user:pass@ep-xyz.region.aws.neon.tech/dbname`

- **MySQL**:
  ```
  mysql://user:pass@host:port/db
  ```
- **SQLite** (Yerel geliştirme):
  ```
  sqlite:///path/to/db.sqlite
  ```

## Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen bir Pull Request göndermekten çekinmeyin.
