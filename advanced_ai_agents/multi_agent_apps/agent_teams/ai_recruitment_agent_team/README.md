# 💼 AI İşe Alım Ajan Ekibi

Bu Streamlit uygulaması, işe alım sürecini otomatikleştirmek ve düzenlemek için birden fazla yapay zeka ajanı kullanan tam kapsamlı bir işe alım ekibini simüle eder. Her ajan, özgeçmiş analizi ve aday değerlendirmesinden mülakat planlaması ve iletişime kadar farklı bir işe alım uzmanı rolünü temsil eder - kapsamlı işe alım çözümleri sunmak için birlikte çalışırlar. Sistem, teknik işe alım uzmanları, İK koordinatörleri ve planlama uzmanlarının uzmanlığını tutarlı bir otomatik iş akışında birleştirir.

## Özellikler

#### Özelleştirilmiş Yapay Zeka Ajanları

- Teknik İşe Alım Ajanı: Özgeçmişleri analiz eder ve teknik becerileri değerlendirir
- İletişim Ajanı: Profesyonel e-posta yazışmalarını yönetir
- Planlama Koordinatörü Ajanı: Mülakat planlamasını ve koordinasyonunu yönetir
- Her ajanın belirli uzmanlık alanı vardır ve kapsamlı işe alım için işbirliği yapar

#### Uçtan Uca İşe Alım Süreci
- Otomatik özgeçmiş tarama ve analizi
- Role özel teknik değerlendirme
- Profesyonel aday iletişimi
- Otomatik mülakat planlaması
- Entegre geri bildirim sistemi

## Uygulamayı çalıştırmadan önce yapılması gerekenler

- İşe alım uzmanı için yeni bir Gmail hesabı oluşturun/kullanın
- 2 Adımlı Doğrulamayı etkinleştirin ve Gmail hesabı için bir Uygulama Şifresi oluşturun
- Uygulama Şifresi 16 haneli bir koddur (boşluklar olmadan kullanın) ve buradan oluşturulmalıdır - [Google Uygulama Şifresi](https://support.google.com/accounts/answer/185833?hl=en) Lütfen şifre oluşturma adımlarını takip edin - formatı 'afec wejf awoj fwrv' şeklinde olacaktır (boşlukları kaldırın ve streamlit uygulamasına girin)
- Bir Zoom hesabı oluşturun/kullanın ve API kimlik bilgilerini almak için Zoom App Marketplace'e gidin:
[Zoom Marketplace](https://marketplace.zoom.us)
- Geliştirici Paneline gidin ve yeni bir uygulama oluşturun - Server to Server OAuth'u seçin ve kimlik bilgilerini alın, 3 kimlik bilgisi göreceksiniz - İstemci ID, İstemci Gizli Anahtarı ve Hesap ID
- Bundan sonra, adayın zoom bağlantısının e-posta yoluyla gönderilmesi ve oluşturulması için uygulamaya birkaç kapsam eklemeniz gerekiyor
- Kapsamlar şunlardır: meeting:write:invite_links:admin, meeting:write:meeting:admin, meeting:write:meeting:master, meeting:write:invite_links:master, meeting:write:open_app:admin, user:read:email:admin, user:read:list_users:admin, billing:read:user_entitlement:admin, dashboard:read:list_meeting_participants:admin [son 3'ü isteğe bağlıdır]

## Nasıl Çalıştırılır

1. **Ortam Kurulumu**
   ```bash
   # Depoyu klonlayın
    git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
    cd advanced_ai_agents/multi_agent_apps/agent_teams/ai_recruitment_agent_team
    
   # Bağımlılıkları yükleyin
   pip install -r requirements.txt
   ```

2. **API Anahtarlarını Yapılandırın**
   - GPT-4o erişimi için OpenAI API anahtarı
   - Zoom API kimlik bilgileri (Hesap ID, İstemci ID, İstemci Gizli Anahtarı)
   - İşe Alım Uzmanının E-posta Uygulama Şifresi

3. **Uygulamayı Çalıştırın**
   ```bash
   streamlit run ai_recruitment_agent_team.py
   ```

## Sistem Bileşenleri

- **Özgeçmiş Analiz Ajanı**
  - Beceri eşleştirme algoritması
  - Deneyim doğrulama
  - Teknik değerlendirme
  - Seçim kararı verme

- **E-posta İletişim Ajanı**
  - Profesyonel e-posta taslağı oluşturma
  - Otomatik bildirimler
  - Geri bildirim iletişimi
  - Takip yönetimi

- **Mülakat Planlayıcı Ajanı**
  - Zoom toplantı koordinasyonu
  - Takvim yönetimi
  - Saat dilimi yönetimi
  - Hatırlatma sistemi

- **Aday Deneyimi**
  - Basit yükleme arayüzü
  - Gerçek zamanlı geri bildirim
  - Net iletişim
  - Düzenli süreç

## Teknik Altyapı

- **Çerçeve**: Phidata
- **Model**: OpenAI GPT-4o
- **Entegrasyon**: Zoom API, Phidata'dan EmailTools Aracı
- **PDF İşleme**: PyPDF2
- **Zaman Yönetimi**: pytz
- **Durum Yönetimi**: Streamlit Oturum Durumu

## Sorumluluk Reddi

Bu araç, işe alım sürecine yardımcı olmak için tasarlanmıştır ancak işe alım kararlarında insan yargısının yerini tamamen almamalıdır. Tüm otomatik kararlar, son onay için insan işe alım uzmanları tarafından gözden geçirilmelidir.

## Gelecek Geliştirmeler

- ATS sistemleri ile entegrasyon
- Gelişmiş aday puanlama
- Video mülakat yetenekleri
- Beceri değerlendirme entegrasyonu
- Çoklu dil desteği
