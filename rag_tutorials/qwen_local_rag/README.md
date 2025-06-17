# 🐋 Qwen 3 Yerel RAG Akıl Yürütme Ajanı

Bu RAG Uygulaması, Ollama üzerinden yerel olarak çalışan Qwen 3 ve Gemma 3 modellerini kullanarak güçlü bir Belge Tabanlı Üretim (RAG) sistemi oluşturmayı gösterir. Kullanıcı sorgularına doğru, bağlam duyarlı yanıtlar sağlamak için belge işleme, vektör arama ve web arama yeteneklerini birleştirir.

## Özellikler

- **🧠 Çoklu Yerel LLM Seçenekleri**:

  - Qwen3 (1.7b, 8b) - Alibaba'nın en son dil modelleri
  - Gemma3 (1b, 4b) - Google'ın çok modlu yeteneklere sahip verimli dil modelleri
  - DeepSeek (1.5b) - Alternatif model seçeneği
- **📚 Kapsamlı RAG Sistemi**:

  - PDF belgelerini yükleme ve işleme
  - Web URL'lerinden içerik çıkarma
  - Akıllı parçalama ve gömme
  - Ayarlanabilir eşik değeri ile benzerlik araması
- **🌐 Web Arama Entegrasyonu**:

  - Belge bilgisi yetersiz olduğunda web aramasına geçiş
  - Yapılandırılabilir alan filtreleme
  - Yanıtlarda kaynak atıfı
- **🔄 Esnek Çalışma Modları**:

  - RAG ve doğrudan LLM etkileşimi arasında geçiş
  - Gerektiğinde web aramasını zorlama
  - Belge alımı için benzerlik eşiklerini ayarlama
- **💾 Vektör Veritabanı Entegrasyonu**:

  - Verimli benzerlik araması için Qdrant vektör veritabanı
  - Belge gömme işlemlerinin kalıcı depolanması

## Başlangıç

### Ön Koşullar

- Yerel olarak [Ollama](https://ollama.ai/) kurulu
- Python 3.8+
- Vektör depolama için Qdrant hesabı (ücretsiz katman mevcut)
- Exa API anahtarı (isteğe bağlı, web arama yeteneği için)

### Kurulum

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd rag_tutorials/qwen_local_rag
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. Ollama kullanarak gerekli modelleri çekin:

```bash
ollama pull qwen3:1.7b # Veya kullanmak istediğiniz başka bir model
ollama pull snowflake-arctic-embed # Veya kullanmak istediğiniz başka bir model
```
4. Qdrant'ı docker üzerinden yerel olarak çalıştırın
```bash
docker pull qdrant/qdrant

docker run -p 6333:6333 -p 6334:6334 \
    -v "$(pwd)/qdrant_storage:/qdrant/storage:z" \
    qdrant/qdrant
```


4. API anahtarlarınızı alın:

   - Exa API anahtarı (isteğe bağlı, web araması için)
   
5. Uygulamayı çalıştırın:

```bash
streamlit run qwen_local_rag_agent.py
```

## Nasıl Çalışır

1. **Belge İşleme**:

   - PDF dosyaları PyPDFLoader kullanılarak işlenir
   - Web içeriği WebBaseLoader kullanılarak çıkarılır
   - Belgeler RecursiveCharacterTextSplitter ile parçalara ayrılır
2. **Vektör Veritabanı**:

   - Belge parçaları Ollama'nın gömme modelleri kullanılarak gömülür
   - Gömme işlemleri Qdrant vektör veritabanında saklanır
   - Benzerlik araması sorguya göre ilgili belgeleri getirir
3. **Sorgu İşleme**:

   - Kullanıcı sorguları en iyi bilgi kaynağını belirlemek için analiz edilir
   - Sistem benzerlik eşiği kullanarak belge alaka düzeyini kontrol eder
   - İlgili belge bulunamazsa web aramasına geçer
4. **Yanıt Üretimi**:

   - Yerel LLM (Qwen/Gemma) alınan bağlama göre yanıtlar üretir
   - Kaynaklar belirtilir ve kullanıcıya gösterilir
   - Web arama sonuçları kullanıldığında açıkça belirtilir

## Yapılandırma Seçenekleri

- **Model Seçimi**: Farklı Qwen, Gemma ve DeepSeek modelleri arasında seçim yapın
- **RAG Modu**: RAG etkin ve doğrudan LLM etkileşimi arasında geçiş yapın
- **Arama Ayarı**: Belge alımı için benzerlik eşiğini ayarlayın
- **Web Araması**: Web araması yedeklemesini etkinleştirin/devre dışı bırakın ve alan filtrelemeyi yapılandırın

## Kullanım Alanları

- **Belge S&C**: Yüklediğiniz belgeler hakkında sorular sorun
- **Araştırma Asistanı**: Belge bilgisini web araması ile birleştirin
- **Yerel Gizlilik**: Hassas belgeleri harici API'lere veri göndermeden işleyin
- **Çevrimdışı Çalışma**: Sınırlı veya internet erişimi olmadan gelişmiş AI yeteneklerini çalıştırın

## Gereksinimler

Tüm bağımlılıkların listesi için `requirements.txt` dosyasına bakın.
