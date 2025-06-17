# PharmaQuery

## Genel Bakış
PharmaQuery, farmasötik alanda araştırma makaleleri ve belgelerden anlamlı içgörüler elde etmek için tasarlanmış gelişmiş bir Farmasötik İçgörü Alma Sistemidir.

## Demo
https://github.com/user-attachments/assets/c12ee305-86fe-4f71-9219-57c7f438f291

## Özellikler
- **Doğal Dil Sorgulama**: Farmasötik endüstri hakkında karmaşık sorular sorun ve özlü, doğru yanıtlar alın.
- **Özel Veritabanı**: Alma sisteminin bilgi tabanını geliştirmek için kendi araştırma belgelerinizi yükleyin.
- **Benzerlik Arama**: AI gömme işlemleri kullanarak sorgunuz için en ilgili belgeleri getirir.
- **Streamlit Arayüzü**: Sorgular ve belge yüklemeleri için kullanıcı dostu arayüz.

## Kullanılan Teknolojiler
- **Programlama Dili**: [Python 3.10+](https://www.python.org/downloads/release/python-31011/)
- **Framework**: [LangChain](https://www.langchain.com/)
- **Veritabanı**: [ChromaDB](https://www.trychroma.com/)
- **Modeller**:
  - Gömme: [Google Gemini API (embedding-001)](https://ai.google.dev/gemini-api/docs/embeddings)
  - Sohbet: [Google Gemini API (gemini-1.5-pro)](https://ai.google.dev/gemini-api/docs/models/gemini#gemini-1.5-pro)
- **PDF İşleme**: [PyPDFLoader](https://python.langchain.com/docs/integrations/document_loaders/pypdfloader/)
- **Belge Bölücü**: [SentenceTransformersTokenTextSplitter](https://python.langchain.com/api_reference/text_splitters/sentence_transformers/langchain_text_splitters.sentence_transformers.SentenceTransformersTokenTextSplitter.html)

## Gereksinimler
1. **Bağımlılıkları Yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Uygulamayı Çalıştırın**:
   ```bash
   streamlit run app.py
   ```

3. **Uygulamayı Kullanın**:
   - Google API Anahtarınızı kenar çubuğuna yapıştırın.
   - Ana arayüzde sorgunuzu girin.
   - İsteğe bağlı olarak, veritabanını geliştirmek için kenar çubuğunda araştırma makaleleri yükleyin.

## :mailbox: Benimle İletişime Geçin
<img align="right" src="https://media.giphy.com/media/2HtWpp60NQ9CU/giphy.gif" alt="handshake gif" width="150">

<p align="left">
  <a href="https://linkedin.com/in/codewithcharan" target="blank"><img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/linked-in-alt.svg" alt="codewithcharan" height="30" width="40" style="margin-right: 10px" /></a>
  <a href="https://instagram.com/joyboy._.ig" target="blank"><img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/instagram.svg" alt="__mr.__.unique" height="30" width="40" /></a>
  <a href="https://twitter.com/Joyboy_x_" target="blank"><img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/twitter.svg" alt="codewithcharan" height="30" width="40" style="margin-right: 10px" /></a>
</p>