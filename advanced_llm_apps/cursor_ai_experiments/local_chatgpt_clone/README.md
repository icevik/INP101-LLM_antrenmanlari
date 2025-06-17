## 🦙💬 Llama-3 Kullanarak ChatGPT Klonu
Bu proje, Llama-3 modelini kullanarak bilgisayarınızda yerel olarak çalışan bir ChatGPT klonu oluşturmayı göstermektedir. Uygulama, Python ve Streamlit kullanılarak geliştirilmiş olup, dil modeliyle etkileşim için kullanıcı dostu bir arayüz sunmaktadır. En iyisi, tamamen ücretsiz ve internet bağlantısı gerektirmez!

### Özellikler
- İnternet bağlantısına ihtiyaç duymadan bilgisayarınızda yerel olarak çalışır ve tamamen ücretsizdir.
- Yanıtlar oluşturmak için Llama-3 instruct modelini kullanır
- Sorunsuz etkileşim için sohbet benzeri bir arayüz sunar

### Nasıl Başlanır?

1. GitHub deposunu klonlayın

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_tools_frameworks/local_chatgpt_clone
```
2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```
3. [LM Studio masaüstü uygulamasını](https://lmstudio.ai/) indirin ve yükleyin. Llama-3 instruct modelini indirin.

4. LM Studio'da sunucuyu başlatarak Llama-3 modelini OpenAI API'si olarak açın. Bu [video rehberini](https://x.com/Saboo_Shubham_/status/1783715814790549683) izleyin.

5. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run chatgpt_clone_llama3.py
```

