# 🤖 AutoRAG: GPT-4o ve Vektör Veritabanı ile Otonom RAG
Bu Streamlit uygulaması, OpenAI'nin GPT-4o modeli ve PgVector veritabanı kullanarak Otonom Alım-Güçlendirilmiş Üretim (RAG) sistemini uygular. Kullanıcıların PDF belgelerini yüklemesine, bunları bir bilgi tabanına eklemesine ve AI asistanına hem bilgi tabanından hem de web aramalarından bağlam ile sorgu yapmasına olanak tanır.

### Özellikler
- AI asistanı ile etkileşim için sohbet arayüzü
- PDF belge yükleme ve işleme
- PostgreSQL ve Pgvector kullanarak bilgi tabanı entegrasyonu
- DuckDuckGo kullanarak web arama yeteneği
- Asistan verilerinin ve konuşmaların kalıcı depolanması

### Nasıl Başlanır?

1. GitHub deposunu klonlayın
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/autonomous_rag
```

2. Gerekli bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

3. PgVector Veritabanının çalıştığından emin olun:
Uygulama, PgVector'ün [localhost:5532](http://localhost:5532/) adresinde çalışmasını bekler. Kurulumunuz farklıysa, koddaki yapılandırmayı ayarlayın.

```bash
docker run -d \
  -e POSTGRES_DB=ai \
  -e POSTGRES_USER=ai \
  -e POSTGRES_PASSWORD=ai \
  -e PGDATA=/var/lib/postgresql/data/pgdata \
  -v pgvolume:/var/lib/postgresql/data \
  -p 5532:5432 \
  --name pgvector \
  phidata/pgvector:16
```

4. Streamlit Uygulamasını Çalıştırın
```bash
streamlit run autorag.py
```
