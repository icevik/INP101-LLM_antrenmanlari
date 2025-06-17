## ModelsLab Müzik Üreteci

Bu, ModelsLab API ve OpenAI'nin GPT-4 modelini kullanarak müzik üretmenize olanak tanıyan Streamlit tabanlı bir uygulamadır. Kullanıcılar, üretmek istedikleri müzik türünü açıklayan bir metin girebilir ve uygulama, verilen metne göre MP3 formatında bir müzik parçası üretecektir.

## Özellikler

- **Müzik Üretme**: Müzik üretimi için detaylı bir metin girin (tür, enstrümanlar, ruh hali vb.) ve uygulama bir müzik parçası üretecektir.
- **MP3 Çıktısı**: Üretilen müzik MP3 formatında olup, dinlenebilir veya indirilebilir.
- **Kullanıcı Dostu Arayüz**: Kullanım kolaylığı için basit ve temiz bir Streamlit arayüzü.
- **API Anahtarı Entegrasyonu**: Çalışması için hem OpenAI hem de ModelsLab API anahtarları gereklidir. API anahtarları, kimlik doğrulama için kenar çubuğuna girilir.

## Kurulum

### Gereksinimler

1. **API Anahtarları**:
   - **OpenAI API Anahtarı**: API anahtarınızı almak için [OpenAI](https://platform.openai.com/api-keys) adresinden kayıt olun.
   - **ModelsLab API Anahtarı**: API anahtarınızı almak için [ModelsLab](https://modelslab.com/dashboard/api-keys) adresinden kayıt olun.

2. **Python 3.8+**: Python 3.8 veya daha yüksek bir sürümün yüklü olduğundan emin olun.

### Kurulum
1. Bu depoyu klonlayın:
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps
   cd ai_agent_tutorials/ai_models_lab_music_generator_agent
   ```

2. Gerekli Python paketlerini yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

### Uygulamayı Çalıştırma

1. Streamlit uygulamasını başlatın:
   ```bash
   streamlit run models_lab_music_generator_agent.py
   ```

2. Uygulama arayüzünde:
   - Bir müzik üretme metni girin
   - "Müzik Üret" düğmesine tıklayın
   - Müziği dinleyin ve indirin.