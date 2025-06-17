# 🖥️ Hibrit Arama ile Yerel RAG Uygulaması

Hibrit Arama (RAG) ve yerel LLM'leri kullanarak kapsamlı cevaplar sunan güçlü bir belge Soru-Cevap uygulaması. Sağlam belge işleme ve erişim için RAGLite ve sezgisel bir sohbet arayüzü için Streamlit ile geliştirilen bu sistem, belgeye özgü bilgileri yerel LLM yetenekleriyle birleştirerek doğru ve bağlamsal yanıtlar sunar.

## Demo:

https://github.com/user-attachments/assets/375da089-1ab9-4bf4-b6f3-733f44e47403

## Hızlı Başlangıç

Hemen test etmek için, bu test edilmiş model yapılandırmalarını kullanın:
```bash
# LLM Modeli
bartowski/Llama-3.2-3B-Instruct-GGUF/Llama-3.2-3B-Instruct-Q4_K_M.gguf@4096

# Embedder Modeli
lm-kit/bge-m3-gguf/bge-m3-Q4_K_M.gguf@1024
```
Bu modeller performans ve kaynak kullanımı açısından iyi bir denge sunar ve 8GB RAM'li bir MacBook Air M2'de bile birlikte iyi çalıştığı doğrulanmıştır.

## Özellikler

- **Yerel LLM Entegrasyonu**:
  - Yerel çıkarım için llama-cpp-python modellerini kullanır
  - Çeşitli kuantizasyon formatlarını destekler (Q4_K_M önerilir)
  - Yapılandırılabilir bağlam penceresi boyutları

- **Belge İşleme**:
  - PDF belge yükleme ve işleme
  - Otomatik metin parçalama ve gömme
  - Anlamsal ve anahtar kelime eşleştirmeyi birleştiren hibrit arama
  - Daha iyi bağlam seçimi için yeniden sıralama

- **Çoklu Model Entegrasyonu**:
  - Metin üretimi için yerel LLM (örn. Llama-3.2-3B-Instruct)
  - BGE modelleri kullanarak yerel gömme
  - Yerel yeniden sıralama için FlashRank

## Ön Koşullar

1. **spaCy Modelini Yükleyin**:
   ```bash
   pip install https://github.com/explosion/spacy-models/releases/download/xx_sent_ud_sm-3.7.0/xx_sent_ud_sm-3.7.0-py3-none-any.whl
   ```

2. **Hızlandırılmış llama-cpp-python Yükleyin** (İsteğe bağlı ama önerilir):
   ```bash
   # Yükleme değişkenlerini yapılandırın
   LLAMA_CPP_PYTHON_VERSION=0.3.2
   PYTHON_VERSION=310 # 3.10, 3.11, 3.12
   ACCELERATOR=metal  # Mac için
   # ACCELERATOR=cu121  # NVIDIA GPU için
   PLATFORM=macosx_11_0_arm64  # Mac için
   # PLATFORM=linux_x86_64  # Linux için
   # PLATFORM=win_amd64  # Windows için

   # Hızlandırılmış sürümü yükleyin
   pip install "https://github.com/abetlen/llama-cpp-python/releases/download/v$LLAMA_CPP_PYTHON_VERSION-$ACCELERATOR/llama_cpp_python-$LLAMA_CPP_PYTHON_VERSION-cp$PYTHON_VERSION-cp$PYTHON_VERSION-$PLATFORM.whl"
   ```

3. **Bağımlılıkları Yükleyin**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/rag_tutorials/local_hybrid_search_rag
   pip install -r requirements.txt
   ```

## Model Kurulumu

RAGLite, llama-cpp-python modellerini kullanarak LiteLLM'yi genişletir. Bir llama.cpp modeli seçmek için (örn. bartowski'nin koleksiyonundan), "llama-cpp-python/<hugging_face_repo_id>/<filename>@<n_ctx>" biçiminde bir model tanımlayıcısı kullanın, burada n_ctx, modelin bağlam boyutunu belirten isteğe bağlı bir parametredir.

1. **LLM Model Yolu Formatı**:
   ```
   llama-cpp-python/<repo>/<model>/<filename>@<context_length>
   ```
   Örnek:
   ```
   bartowski/Llama-3.2-3B-Instruct-GGUF/Llama-3.2-3B-Instruct-Q4_K_M.gguf@4096
   ```

2. **Embedder Model Yolu Formatı**:
   ```
   llama-cpp-python/<repo>/<model>/<filename>@<dimension>
   ```
   Örnek:
   ```
   lm-kit/bge-m3-gguf/bge-m3-Q4_K_M.gguf@1024
   ```

## Veritabanı Kurulumu

Uygulama birden fazla veritabanı arka ucu destekler:

- **PostgreSQL** (Önerilen):
  - [Neon](https://neon.tech) adresinde birkaç tıklamayla ücretsiz sunucusuz PostgreSQL veritabanı oluşturun
  - Anında sağlama ve sıfıra ölçeklendirme özelliği edinin
  - Bağlantı dizesi formatı: `postgresql://user:pass@ep-xyz.region.aws.neon.tech/dbname`

## Nasıl Çalıştırılır

1. **Uygulamayı Başlatın**:
   ```bash
   streamlit run local_main.py
   ```

2. **Uygulamayı Yapılandırın**:
   - LLM model yolunu girin
   - Embedder model yolunu girin
   - Veritabanı URL'sini ayarlayın
   - "Yapılandırmayı Kaydet"e tıklayın

3. **Belgeleri Yükleyin**:
   - Arayüz üzerinden PDF dosyalarını yükleyin
   - İşlemin tamamlanmasını bekleyin

4. **Sohbete Başlayın**:
   - Belgeleriniz hakkında sorular sorun
   - Yerel LLM kullanarak yanıtlar alın
   - Gerektiğinde genel bilgiye geri dönün

## Notlar

- Çoğu kullanım durumu için 4096 bağlam penceresi boyutu önerilir
- Q4_K_M kuantizasyonu hız ve kalite açısından iyi bir denge sunar
- 1024 boyutlu BGE-M3 embedder'ı optimaldir
- Yerel modeller yeterli RAM ve CPU/GPU kaynakları gerektirir
- Mac için Metal hızlandırma, NVIDIA GPU'lar için CUDA mevcuttur

## Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen bir Pull Request göndermekten çekinmeyin.
