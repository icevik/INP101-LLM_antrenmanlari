## 🎙️ OpenAI SDK ile Sesli RAG

Bu script, OpenAI'nin SDK'sı ve Streamlit kullanarak sesli bir Retrieval-Augmented Generation (RAG) sistemi oluşturmayı gösterir. Uygulama, kullanıcıların PDF belgeleri yüklemesine, soru sormasına ve OpenAI'nin metin-konuşma özelliklerini kullanarak hem metin hem de sesli yanıtlar almasına olanak tanır.

### Özellikler

- OpenAI SDK kullanarak sesli bir RAG sistemi oluşturur
- PDF belge işleme ve parçalama desteği
- Verimli benzerlik araması için Qdrant'ı vektör veritabanı olarak kullanır
- Birden fazla ses seçeneği ile gerçek zamanlı metin-konuşma uygular
- Kullanıcı dostu Streamlit arayüzü sağlar
- Oluşturulan sesli yanıtların indirilmesine izin verir
- Birden fazla belge yükleme ve takip desteği

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/voice_rag_openaisdk
```

2. Gerekli bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

3. API anahtarlarınızı ayarlayın:
- [OpenAI API anahtarınızı](https://platform.openai.com/) alın
- [Qdrant Cloud](https://cloud.qdrant.io/) hesabı oluşturun ve API anahtarınızı ve URL'nizi alın
- Kimlik bilgilerinizle bir `.env` dosyası oluşturun:
```bash
OPENAI_API_KEY='your-openai-api-key'
QDRANT_URL='your-qdrant-url'
QDRANT_API_KEY='your-qdrant-api-key'
```

4. Sesli RAG uygulamasını çalıştırın:
```bash
streamlit run rag_voice.py
```

5. Web tarayıcınızı açın ve konsol çıktısında verilen URL'ye giderek Sesli RAG sistemiyle etkileşime geçin.

### Nasıl Çalışır?

1. **Belge İşleme:** 
   - Streamlit arayüzü üzerinden PDF belgeleri yükleyin
   - Belgeler, LangChain'in RecursiveCharacterTextSplitter'ı kullanılarak parçalara ayrılır
   - Her parça, FastEmbed kullanılarak gömülür ve Qdrant'a depolanır

2. **Sorgu İşleme:**
   - Kullanıcı soruları gömülere dönüştürülür
   - Benzer belgeler Qdrant'tan alınır
   - Bir işleme ajanı, konuşma dostu, net bir yanıt oluşturur
   - Bir TTS ajanı, yanıtı konuşma sentezi için optimize eder

3. **Ses Oluşturma:**
   - Metin yanıtları, OpenAI'nin TTS'i kullanılarak konuşmaya dönüştürülür
   - Kullanıcılar birden fazla ses seçeneği arasından seçim yapabilir
   - Ses doğrudan oynatılabilir veya MP3 olarak indirilebilir

4. **Özellikler:**
   - Gerçek zamanlı ses akışı
   - Birden fazla ses kişiliği seçeneği
   - Belge kaynak takibi
   - Sesli yanıtlar için indirme özelliği
   - Belge işleme için ilerleme takibi