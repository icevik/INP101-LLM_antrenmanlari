# Cohere Embed-4 ile Görsel RAG 🖼️

Cohere'in en son teknoloji Embed-4 modelini çok modlu gömme için ve Google'ın verimli Gemini 2.5 Flash modelini görüntüler ve PDF sayfaları hakkında soruları yanıtlamak için kullanan güçlü bir görsel Geri Getirme-Güçlendirilmiş Üretim (RAG) sistemi.

## Özellikler

- **Çok Modlu Arama**: Verilen bir metin sorusu için en anlamsal olarak ilgili görüntüyü (veya PDF sayfası görüntüsünü) bulmak için Cohere Embed-4'ü kullanır.
- **Görsel Soru-Cevap**: Alınan görüntü/sayfanın içeriğini analiz etmek ve doğru, bağlam-duyarlı cevaplar üretmek için Google Gemini 2.5 Flash'ı kullanır.
- **Esnek İçerik Kaynakları**: 
    - Önceden yüklenmiş örnek finansal grafikleri ve infografikleri kullanın.
    - Kendi özel görüntülerinizi yükleyin (PNG, JPG, JPEG).
    - **PDF belgelerini yükleyin**: Analiz için sayfaları otomatik olarak görüntü olarak çıkarır.
- **OCR Gerekmez**: Ayrı metin çıkarma adımlarına ihtiyaç duymadan PDF sayfaları içindeki karmaşık görüntüleri ve görsel öğeleri doğrudan işler.
- **Etkileşimli Arayüz**: İçerik yükleme, soru girişi ve sonuç görüntüleme dahil kolay etkileşim için Streamlit ile oluşturulmuştur.
- **Oturum Yönetimi**: Bir oturum içinde yüklenen/yüklenen içeriği (görüntüler ve işlenmiş PDF sayfaları) hatırlar.

## Gereksinimler

- Python 3.8+
- Cohere API anahtarı
- Google Gemini API anahtarı

## Nasıl Çalıştırılır

Uygulamayı kurmak ve çalıştırmak için şu adımları izleyin:

1.  **Klonlayın ve Dizine Gidin**:
    ```bash
    git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
    cd awesome-llm-apps/rag_tutorials/vision_rag_agent
    ```

2.  **Bağımlılıkları Yükleyin**:
    ```bash
    pip install -r requirements.txt
    ```
    *(Diğer gereksinimlerle birlikte en son `PyMuPDF`'in yüklü olduğundan emin olun)*

3.  **API anahtarlarınızı ayarlayın**:
    - Cohere API anahtarını şuradan alın: [https://dashboard.cohere.com/api-keys](https://dashboard.cohere.com/api-keys)
    - Google API anahtarını şuradan alın: [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

4.  **Streamlit uygulamasını çalıştırın**:
    ```bash
    streamlit run vision_rag.py
    ```

5.  **Web Arayüzüne Erişin**:
    - Streamlit terminalinizde yerel bir URL sağlayacaktır (genellikle `http://localhost:8501`).
    - Bu URL'yi web tarayıcınızda açın.

## Nasıl Çalışır

Uygulama iki aşamalı bir RAG süreci izler:

1.  **Geri Getirme**: 
    - Örnek görüntüleri yüklediğinizde veya kendi görüntülerinizi/PDF'lerinizi yüklediğinizde:
        - Normal görüntüler base64 dizelerine dönüştürülür.
        - **PDF'ler sayfa sayfa işlenir**: Her sayfa bir görüntü olarak işlenir, geçici olarak kaydedilir ve base64 dizisine dönüştürülür.
    - Cohere'in `embed-v4.0` modeli (`input_type="search_document"` ile) her görüntü veya PDF sayfası görüntüsü için yoğun bir vektör gömme oluşturmak için kullanılır.
    - Bir soru sorduğunuzda, metin sorgusu aynı `embed-v4.0` modeli (`input_type="search_query"` ile) kullanılarak gömülür.
    - Soru gömme ile tüm görüntü gömme arasında kosinüs benzerliği hesaplanır.
    - En yüksek benzerlik puanına sahip görüntü (normal bir görüntü veya belirli bir PDF sayfası görüntüsü olabilir) en ilgili bağlam olarak alınır.

2.  **Üretim**:
    - Orijinal metin sorusu ve alınan görüntü/sayfa görüntüsü, Google `gemini-2.5-flash-preview-04-17` modeline girdi olarak geçirilir.
    - Gemini, soru bağlamında görüntü içeriğini analiz eder ve metinsel bir cevap üretir.

## Kullanım

1.  Yan çubukta Cohere ve Google API anahtarlarınızı girin.
2.  İçerik yükleyin:
    - Yerleşik örnekleri indirmek ve işlemek için **"Örnek Görüntüleri Yükle"** düğmesine tıklayın.
    - *VEYA/VE* Kendi görüntü veya PDF dosyalarınızı yüklemek için **"Kendi Görüntülerinizi veya PDF'lerinizi Yükleyin"** bölümünü kullanın.
3.  İçerik yüklendikten ve işlendikten (gömme oluşturulduktan) sonra, **"Bir Soru Sorun"** bölümü etkinleştirilecektir.
4.  İsteğe bağlı olarak, oturumda şu anda bulunan tüm görüntülerin ve işlenmiş PDF sayfalarının küçük resimlerini görmek için **"Yüklenen Görüntüleri Görüntüle"** bölümünü genişletin.
5.  Yüklenen içerik hakkındaki sorunuzu metin giriş alanına yazın.
6.  **"Görsel RAG'ı Çalıştır"** düğmesine tıklayın.
7.  Sonuçları görüntüleyin:
    - Sorunuza en alakalı olduğu düşünülen **Alınan Görüntü/Sayfa** (başlık, uygulanabilirse kaynak PDF ve sayfa numarasını belirtir).
    - Görüntü ve soruya dayalı olarak Gemini'den **Üretilen Cevap**.

## Kullanım Alanları

- Finansal grafikleri analiz edin ve anahtar rakamları veya eğilimleri çıkarın.
- Görüntüler veya PDF'ler içindeki diyagramlar, akış şemaları veya infografikler hakkında belirli soruları yanıtlayın.
- Açık OCR olmadan ekran görüntüleri veya PDF sayfaları içindeki tablolardan veya metinlerden bilgi çıkarın.
- Doğal dil kullanarak görüntüler ve PDF'lerden görsel bilgi tabanları oluşturun ve sorgulayın.
- Çok sayfalı raporlar dahil olmak üzere çeşitli karmaşık görsel belgelerin içeriğini anlayın.

## Not

- Görüntü ve PDF işleme (sayfa işleme + gömme) zaman alabilir, özellikle çok sayıda öğe veya büyük dosyalar için. Örnek görüntüler ilk yüklemeden sonra önbelleğe alınır; PDF işleme şu anda bir oturum içinde her yüklemede gerçekleşir.
- API anahtarlarınızın kullanılan Cohere ve Gemini modelleri için gerekli izinlere ve kotalara sahip olduğundan emin olun.
- Cevabın kalitesi hem alınan görüntünün ilgisine hem de Gemini modelinin soruya dayalı olarak görüntüyü yorumlama yeteneğine bağlıdır.
