## 🌍 AI Seyahat Planlayıcı MCP Ajanı

Bu, kullanıcıların AI kullanarak seyahat planlarını oluşturmalarına yardımcı olan Streamlit tabanlı bir uygulamadır. Uygulama, hava durumu tahminleri, haritalar ve takvim entegrasyonu dahil olmak üzere kapsamlı bir seyahat planlama deneyimi sunmak için çeşitli mcp sunucularıyla entegre olur.

## Özellikler

### MCP Sunucuları Entegrasyonu

Bu proje, kapsamlı bir seyahat planlama deneyimi sunmak için çeşitli MCP (Model Context Protocol) sunucularını kullanır:

### 1. Hava Durumu MCP Sunucusu
- **İşlevsellik**: Gerçek zamanlı hava durumu verileri ve tahminleri sağlar

### 2. Haritalar MCP Sunucusu
- **İşlevsellik**: Konum tabanlı hizmetleri ve navigasyonu yönetir
- **Özellikler**:
  - Yerler ve ilgi noktaları arama
  - Detaylı yer bilgisi alma
  - Araç/yürüyüş yönlendirmeleri alma

### 3. Takvim MCP Sunucusu
- **İşlevsellik**: Takvim etkinliklerini ve planlamayı yönetir
- **Özellikler**:
  - Takvim etkinlikleri oluşturma ve yönetme
  - Saat dilimi dönüşümlerini yönetme
  - Hatırlatıcılar ve bildirimler planlama
- **Entegrasyon**: `calendar_mcp.py` içinde uygulanmıştır

### 4. Rezervasyon MCP Sunucusu
- **İşlevsellik**: Airbnb MCP sunucusu kullanılmıştır


## Kurulum

### Gereksinimler 

1. **API Anahtarları ve Kimlik Bilgileri**:
    - **Google Maps API Anahtarı**: Google Cloud Console'dan bir Google Maps API Anahtarı ayarlayın
    - **Google Calendar API**: Calendar API Anahtarını etkinleştirin ve yapılandırın
    - **Google OAuth Kimlik Bilgileri**: Kimlik doğrulama için Client ID, Client Secret ve Refresh Token
    - **AccuWeather API ANAHTARI**: AccuWeather API anahtarı alın https://developer.accuweather.com/
    - **OpenAI API Anahtarı**: OpenAI'da kaydolun ve API anahtarınızı alın.

2. **Python 3.8+**: Python 3.8 veya daha yüksek bir sürümün yüklü olduğundan emin olun.

### Yükleme

1. Bu depoyu klonlayın:
   ```bash
   git clone https://github.com/yourusername/ai_travel_planner_mcp_agent_team
   cd ai_travel_planner_mcp_agent_team
   ```

2. Gerekli Python paketlerini yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

3. Ortam değişkenlerini ayarlayın:
   Proje kök dizininde aşağıdaki değişkenlerle bir `.env` dosyası oluşturun:
   ```
   GOOGLE_CLIENT_ID=
   GOOGLE_CLIENT_SECRET=
   GOOGLE_REFRESH_TOKEN=
   GOOGLE_MAPS_API_KEY=
   OPENAI_API_KEY=
   ACCUWEATHER_API_KEY=
   ```

### Uygulamayı Çalıştırma

1. Google Calendar için OAuth token'ı oluşturun

2. Streamlit uygulamasını başlatın:
   ```bash
   streamlit run app.py
   ```

3. Uygulama arayüzünde:
   - Tercihlerinizi yapılandırmak için kenar çubuğunu kullanın
   - Seyahat detaylarınızı girin

## Proje Yapısı

- `app.py`: Ana Streamlit uygulaması
- `calendar_mcp.py`: Takvim mcp entegrasyon işlevselliği
- `requirements.txt`: Proje bağımlılıkları
- `.env`: Ortam değişkenleri

## Takvim MCP Entegrasyonu

`calendar_mcp.py` modülü, MCP (Model Context Protocol) çerçevesi aracılığıyla Google Calendar ile sorunsuz entegrasyon sağlar. Bu entegrasyon, seyahat planlayıcının şunları yapmasına olanak tanır:

- **Etkinlik Oluşturma**: Seyahat aktiviteleri, uçuşlar ve konaklamalar için otomatik olarak takvim etkinlikleri oluşturma
- **Plan Yönetimi**: Saat dilimi dönüşümlerini ve plan çakışmalarını yönetme
- **Etkinlik Detayları**: Şunları içeren kapsamlı etkinlik bilgileri:
  - Google Maps bağlantıları ile konum detayları
  - Etkinlik zamanı için hava durumu tahminleri
  - Seyahat süresi ve ulaşım detayları
  - Notlar ve hatırlatıcılar

### Takvim Kurulumu

1. **OAuth Kimlik Doğrulama**:
   - Uygulama, Google Calendar ile güvenli kimlik doğrulama için OAuth 2.0 kullanır
   - İlk kurulum, yenileme token'ı oluşturmayı gerektirir
   - Yenileme token'ları `.env` dosyasında güvenli bir şekilde saklanır

2. **Etkinlik Oluşturma**:
   ```python
   # Takvim etkinliği oluşturma örneği
   event = {
       'summary': 'Paris\'e Uçuş',
       'location': 'Charles de Gaulle Havalimanı',
       'description': 'Uçuş detayları ve hava durumu tahmini',
       'start': {'dateTime': '2024-04-20T10:00:00', 'timeZone': 'Europe/Paris'},
       'end': {'dateTime': '2024-04-20T12:00:00', 'timeZone': 'Europe/Paris'}
   }
   ```
