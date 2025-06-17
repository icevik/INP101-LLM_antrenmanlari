# 📑 Notion MCP Ajanı

Notion MCP (Model Context Protocol) sunucusu aracılığıyla doğal dil kullanarak Notion sayfalarınızla etkileşim kurmanızı sağlayan terminal tabanlı bir Notion Ajanı.

## Özellikler

- Komut satırı arayüzü üzerinden Notion sayfalarıyla etkileşim
- Notion sayfalarınızda güncelleme, ekleme ve alma işlemleri yapabilme
- Bloklar, listeler, tablolar ve diğer Notion yapılarını oluşturma ve düzenleme
- Bloklara yorum ekleme
- Belirli bilgileri arama
- Çoklu etkileşimler için konuşma bağlamını hatırlama
- Kalıcı konuşmalar için oturum yönetimi

## Ön Koşullar

- Python 3.9+
- Yönetici izinlerine sahip bir Notion hesabı
- Bir Notion Entegrasyon tokeni
- Bir OpenAI API anahtarı

## Kurulum

1. Depoyu klonlayın
2. Gerekli Python paketlerini yükleyin:

```bash
pip install -r requirements.txt
```

3. Notion MCP sunucusunu yükleyin (uygulamayı çalıştırdığınızda otomatik olarak yapılacaktır)

## Notion Entegrasyonu Kurulumu

### Notion Entegrasyonu Oluşturma

1. [Notion Entegrasyonları](https://www.notion.so/my-integrations) sayfasına gidin
2. "New integration" (Yeni entegrasyon) düğmesine tıklayın
3. Entegrasyonunuza bir isim verin (örn. "Notion Asistanı")
4. Gerekli yetenekleri seçin (İçerik Okuma ve Yazma)
5. Gönderin ve "Internal Integration Token" (Dahili Entegrasyon Tokeni) değerini kopyalayın

### Notion Sayfanızı Entegrasyonla Paylaşma

1. Notion sayfanızı açın
2. Sayfanın sağ üst köşesindeki üç noktaya (⋮) tıklayın
3. Açılır menüden "Add connections" (Bağlantı ekle) seçeneğini seçin
4. Arama kutusunda entegrasyon adınızı arayın
5. Entegrasyonunuzu sayfaya eklemek için üzerine tıklayın
6. Görünen iletişim kutusunda "Confirm" (Onayla) düğmesine tıklayarak onaylayın

Alternatif olarak, "Share" (Paylaş) düğmesi üzerinden de paylaşabilirsiniz:
1. Sağ üstteki "Share" (Paylaş) düğmesine tıklayın
2. Paylaşım iletişim kutusunda entegrasyon adınızı arayın (önce "@" işareti)
3. Entegrasyonunuzu eklemek için üzerine tıklayın
4. Sayfaya erişim izni vermek için "Invite" (Davet et) düğmesine tıklayın

Her iki yöntem de entegrasyonunuza sayfaya ve içeriğine tam erişim sağlayacaktır.

### Notion Sayfa ID'nizi Bulma

1. Notion sayfanızı bir tarayıcıda açın
2. URL'yi kopyalayın, şuna benzer görünecektir:
   `https://www.notion.so/workspace/Your-Page-1f5b8a8ba283...`
3. ID, son tire işaretinden sonra ve herhangi bir sorgu parametresinden önceki kısımdır
   Örnek: `1f5b8a8bad058a7e39a6`

## Yapılandırma

Ajanı çevre değişkenleri kullanarak yapılandırabilirsiniz:

- `NOTION_API_KEY`: Notion Entegrasyon tokeniniz
- `OPENAI_API_KEY`: OpenAI API anahtarınız
- `NOTION_PAGE_ID`: Notion sayfanızın ID'si

Alternatif olarak, bu değerleri doğrudan betik içinde ayarlayabilirsiniz.

## Kullanım

Ajanı komut satırından çalıştırın:

```bash
python notion_mcp_agent.py
```

Ajanı başlattığınızda, Notion sayfa ID'nizi girmeniz istenecektir. Şunları yapabilirsiniz:
1. İstekte sayfa ID'nizi girin
2. Varsayılan sayfa ID'sini kullanmak için hiçbir şey yazmadan Enter tuşuna basın (ayarlanmışsa)
3. Sayfa ID'sini doğrudan komut satırı argümanı olarak verin (istek atlayarak):

```bash
python notion_mcp_agent.py sayfa-id-niz-buraya
```

### Konuşma Akışı

Ajanı her başlattığınızda, konuşma bağlamını korumak için benzersiz bir kullanıcı ID'si ve oturum ID'si oluşturur. Bu, ajanın önceki etkileşimleri hatırlamasını ve uygulamayı kapatıp yeniden başlattıktan sonra bile tutarlı konuşmalara devam etmesini sağlar.

Konuşmadan çıkmak için istediğiniz zaman `exit`, `quit`, `bye` veya `goodbye` yazabilirsiniz.

## Örnek Sorgular

- "Notion sayfamda neler var?"
- "'Bugünkü toplantı notları' yazan yeni bir paragraf ekle"
- "Üç öğeli bir madde işaretli liste oluştur: Elma, Muz, Portakal"
- "İlk paragrafa 'Bu iyi görünüyor!' yazan bir yorum ekle"
- "Toplantılardan bahseden yerleri ara"
- "Şimdiye kadar olan konuşmamızı özetle"

## Lisans

MIT