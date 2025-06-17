# 📠 Veritabanı Yönlendirmeli RAG Ajanı

Akıllı sorgu yönlendirmesi ile gelişmiş bir RAG Ajanı uygulamasını gösteren bir Streamlit uygulaması. Sistem, kullanıcı sorgularına güvenilir ve doğru yanıtlar sağlamak için akıllı yedek mekanizmaları ile birden fazla özelleştirilmiş veritabanını birleştirir.

## Özellikler

- **Belge Yükleme**: Kullanıcılar belirli bir şirketle ilgili birden fazla PDF belgesi yükleyebilir. Bu belgeler işlenir ve üç veritabanından birinde saklanır: Ürün Bilgileri, Müşteri Desteği & SSS veya Finansal Bilgiler.
  
- **Doğal Dil Sorgulama**: Kullanıcılar doğal dilde sorular sorabilir. Sistem, sorguyu bir phidata ajanı kullanarak en uygun veritabanına otomatik olarak yönlendirir.

- **RAG Orkestrasyonu**: En ilgili bilgilerin alınmasını ve kullanıcıya sunulmasını sağlamak için Langchain kullanarak RAG sürecini orkestra eder.

- **Yedek Mekanizması**: Veritabanlarında ilgili belge bulunamazsa, web araştırması yapmak ve bir yanıt sağlamak için DuckDuckGo arama aracına sahip bir LangGraph ajanı kullanılır.

## Nasıl Çalıştırılır?

1. **Depoyu Klonlayın**:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd rag_tutorials/rag_database_routing
   ```

2. **Bağımlılıkları Yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Uygulamayı Çalıştırın**:
   ```bash
   streamlit run rag_database_routing.py
   ```

4. **OpenAI API Anahtarı Alın**: Uygulamada kullanılan dil modellerini başlatmak için gerekli olan bir OpenAI API anahtarı alın ve uygulamada ayarlayın.

5. **Qdrant Cloud Kurulumu** 
- [Qdrant Cloud](https://cloud.qdrant.io/) adresini ziyaret edin
- Bir hesap oluşturun veya giriş yapın
- Yeni bir küme oluşturun
- Kimlik bilgilerinizi alın:
   - Qdrant API Anahtarı: API Anahtarları bölümünde bulunur
   - Qdrant URL: Küme URL'niz (format: https://xxx-xxx.aws.cloud.qdrant.io)

5. **Belgeleri Yükleyin**: İstenen veritabanına PDF belgeleri eklemek için belge yükleme bölümünü kullanın.

6. **Sorular Sorun**: Sorgu bölümüne sorularınızı girin. Uygulama, sorunuzu uygun veritabanına yönlendirecek ve bir yanıt sağlayacaktır.

## Kullanılan Teknolojiler

- **Langchain**: Bilgilerin verimli bir şekilde alınması ve oluşturulmasını sağlamak için RAG orkestrasyonu için kullanılır.
- **Phidata Ajanı**: Belirli bir sorgu için en uygun veritabanını belirlemek için yönlendirici ajan olarak kullanılır.
- **LangGraph Ajanı**: Gerektiğinde web araştırması yapmak için DuckDuckGo'yu kullanan bir yedek mekanizması olarak görev yapar.
- **Streamlit**: Belge yükleme ve sorgulama için kullanıcı dostu bir arayüz sağlar.
- **Qdrant**: Veritabanlarını yönetmek, belge gömme işlemlerini verimli bir şekilde saklamak ve almak için kullanılır.

## Nasıl Çalışır?

**1. Sorgu Yönlendirme**
Sistem üç aşamalı bir yönlendirme yaklaşımı kullanır:
- Tüm veritabanlarında vektör benzerlik araması
- Belirsiz sorgular için LLM tabanlı yönlendirme
- Bilinmeyen konular için web arama yedeği

**2. Belge İşleme**
- PDF'lerden otomatik metin çıkarma
- Örtüşen akıllı metin parçalama
- Vektör gömme oluşturma
- Verimli veritabanı depolama

**3. Yanıt Oluşturma**
- Bağlam duyarlı alım
- Akıllı belge birleştirme
- Güven tabanlı yanıtlar
- Web araştırma entegrasyonu