# 🔄 Düzeltme RAG Ajanı
LangGraph kullanarak düzeltme çok aşamalı iş akışı uygulayan gelişmiş bir Retrieval-Augmented Generation (RAG) sistemi. Bu sistem, kapsamlı ve doğru yanıtlar sağlamak için belge alımı, ilgililik derecelendirmesi, sorgu dönüşümü ve web aramasını birleştirir.

## Özellikler

- **Akıllı Belge Alımı**: Verimli belge alımı için Qdrant vektör deposu kullanır
- **Belge İlgililik Derecelendirmesi**: Belge ilgililiğini değerlendirmek için Claude 3.5 sonnet kullanır
- **Sorgu Dönüşümü**: Gerektiğinde sorguları optimize ederek arama sonuçlarını iyileştirir
- **Web Arama Yedeklemesi**: Yerel belgeler yetersiz olduğunda Tavily API'sini web araması için kullanır
- **Çoklu Model Yaklaşımı**: Farklı görevler için OpenAI gömme ve Claude 3.5 sonnet'i birleştirir
- **Etkileşimli Arayüz**: Kolay belge yükleme ve sorgulama için Streamlit ile oluşturulmuştur

## Nasıl Çalıştırılır?

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd rag_tutorials/corrective_rag
   ```

2. **Bağımlılıkları Yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

3. **API Anahtarlarını Ayarlayın**:
   Aşağıdaki API anahtarlarını almanız gerekecek:
   - [OpenAI API anahtarı](https://platform.openai.com/api-keys) (gömme için)
   - [Anthropic API anahtarı](https://console.anthropic.com/settings/keys) (LLM olarak Claude 3.5 sonnet için)
   - [Tavily API anahtarı](https://app.tavily.com/home) (web araması için)
   - Qdrant Cloud Kurulumu
      1. [Qdrant Cloud](https://cloud.qdrant.io/) adresini ziyaret edin
      2. Hesap oluşturun veya giriş yapın
      3. Yeni bir küme oluşturun
      4. Kimlik bilgilerinizi alın:
         - Qdrant API Anahtarı: API Anahtarları bölümünde bulunur
         - Qdrant URL: Küme URL'niz (format: `https://xxx-xxx.aws.cloud.qdrant.io`)

4. **Uygulamayı Çalıştırın**:
   ```bash
   streamlit run corrective_rag.py
   ```

5. **Uygulamayı Kullanın**:
   - Belgeleri yükleyin veya URL'ler sağlayın
   - Sorgu kutusuna sorularınızı girin
   - Adım adım Düzeltme RAG sürecini görüntüleyin
   - Kapsamlı yanıtlar alın

## Teknoloji Yığını

- **LangChain**: RAG orkestrasyonu ve zincirleri için
- **LangGraph**: İş akışı yönetimi için
- **Qdrant**: Belge depolama için vektör veritabanı
- **Claude 3.5 sonnet**: Analiz ve üretim için ana dil modeli
- **OpenAI**: Belge gömme için
- **Tavily**: Web arama yetenekleri için
- **Streamlit**: Kullanıcı arayüzü için
