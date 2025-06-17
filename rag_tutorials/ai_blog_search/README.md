# LangGraph ile Ajanlı RAG: Yapay Zeka Blog Arama

## Genel Bakış
Yapay Zeka Blog Arama, yapay zeka ile ilgili blog yazılarından bilgi alımını geliştirmek için tasarlanmış Ajanlı bir RAG uygulamasıdır. Bu sistem, blog içeriğini almak, işlemek ve analiz etmek için LangChain, LangGraph ve Google'ın Gemini modelini kullanarak kullanıcılara doğru ve bağlamsal olarak ilgili yanıtlar sağlar.

## LangGraph İş Akışı
![LangGraph-Workflow](https://github.com/user-attachments/assets/07d8a6b5-f1ef-4b7e-b47a-4f14a192bd8a)

## Demo
https://github.com/user-attachments/assets/cee07380-d3dc-45f4-ad26-7d944ba9c32b

## Özellikler
- **Belge Alımı:** Blog içeriğini vektör veritabanı olarak Qdrant kullanarak saklar ve alır.
- **Ajanlı Sorgu İşleme:** Bir sorgunun yeniden yazılması, yanıtlanması veya daha fazla alım gerektirip gerektirmediğini belirlemek için yapay zeka destekli bir ajan kullanır.
- **İlgi Değerlendirmesi:** Google'ın Gemini modelini kullanarak otomatik bir ilgi derecelendirme sistemi uygular.
- **Sorgu İyileştirme:** Daha iyi alım sonuçları için kötü yapılandırılmış sorguları geliştirir.
- **Streamlit Arayüzü:** Blog URL'lerini, sorguları girmek ve içgörülü yanıtlar almak için kullanıcı dostu bir arayüz sağlar.
- **Graf Tabanlı İş Akışı:** Verimli karar verme için LangGraph kullanarak yapılandırılmış bir durum grafiği uygular.

## Kullanılan Teknolojiler
- **Programlama Dili**: [Python 3.10+](https://www.python.org/downloads/release/python-31011/)
- **Çerçeve**: [LangChain](https://www.langchain.com/) ve [LangGraph](https://langchain-ai.github.io/langgraph/tutorials/introduction/)
- **Veritabanı**: [Qdrant](https://qdrant.tech/)
- **Modeller**:
  - Gömme: [Google Gemini API (embedding-001)](https://ai.google.dev/gemini-api/docs/embeddings)
  - Sohbet: [Google Gemini API (gemini-2.0-flash)](https://ai.google.dev/gemini-api/docs/models/gemini#gemini-2.0-flash)
- **Blog Yükleyici**: [Langchain WebBaseLoader](https://python.langchain.com/docs/integrations/document_loaders/web_base/)
- **Belge Bölücü**: [RecursiveCharacterTextSplitter](https://python.langchain.com/v0.1/docs/modules/data_connection/document_transformers/recursive_text_splitter/)
- **Kullanıcı Arayüzü (UI)**: [Streamlit](https://docs.streamlit.io/)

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
   - Blog bağlantısını yapıştırın.
   - Blog yazısı hakkındaki sorgunuzu girin.

## :mailbox: Benimle İletişime Geçin
<img align="right" src="https://media.giphy.com/media/2HtWpp60NQ9CU/giphy.gif" alt="handshake gif" width="150">

<p align="left">
  <a href="https://linkedin.com/in/codewithcharan" target="blank"><img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/linked-in-alt.svg" alt="codewithcharan" height="30" width="40" style="margin-right: 10px" /></a>
  <a href="https://instagram.com/joyboy._.ig" target="blank"><img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/instagram.svg" alt="__mr.__.unique" height="30" width="40" /></a>
  <a href="https://twitter.com/Joyboy_x_" target="blank"><img align="center" src="https://raw.githubusercontent.com/rahuldkjain/github-profile-readme-generator/master/src/images/icons/Social/twitter.svg" alt="codewithcharan" height="30" width="40" style="margin-right: 10px" /></a>
</p>

<img src="https://readme-typing-svg.herokuapp.com/?font=Righteous&size=35&center=true&vCenter=true&width=500&height=70&duration=4000&lines=Thanks+for+visiting!+👋;+Message+me+on+Linkedin!;+I'm+always+down+to+collab+:)"/>