# veri bilimi: Veri Toplama ve Doğrulama Merkezi 2

## Amaç

"veri bilimi" odağında çalışan bu uygulama, CSV veya JSON dosyalarını yükler, alan doğrulaması yapar ve temizlenmiş kayıtları SQLite içinde saklar. Kullanıcı için teslim biçimi WEB olarak seçilmiştir; sonuçlar yerel örnek veriyle ölçülebilir biçimde üretilir.

Bu proje local-first çalışan, Flask API, SQLite kayıt katmanı, veri doğrulama, web arayüzü ve otomatik testleri olan tamamlanmış bir MVP'dir.

## Dosya Yapısı

```text
app.py                 Application factory ve HTTP uçları
services/records.py    SQLite erişimi ve iş kuralları
templates/             Web arayüzü
static/                Stil dosyaları
tests/                 API davranış testleri
```

## API

- `GET /health` servis sağlık kontrolü
- `GET /api/records` kayıtları listeleme
- `POST /api/records` doğrulamalı kayıt ekleme
- `GET /api/summary` sayı, toplam ve ortalama metrikleri

## Çalıştırma

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Uygulama `http://127.0.0.1:8000` adresinde çalışır.

## Kalite Kontrolü

```bash
python3 -m compileall .
pytest -q
```
