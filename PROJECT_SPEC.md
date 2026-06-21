# Uzmanlık Proje Tanımı

## Konu

veri bilimi: Veri Toplama ve Doğrulama Merkezi 2

## Problem ve Değer Önerisi

"veri bilimi" odağında çalışan bu uygulama, CSV veya JSON dosyalarını yükler, alan doğrulaması yapar ve temizlenmiş kayıtları SQLite içinde saklar. Kullanıcı için teslim biçimi WEB olarak seçilmiştir; sonuçlar yerel örnek veriyle ölçülebilir biçimde üretilir.

## Uygulama Kapsamı

Bu dikey dilim; yerel veri toplama, doğrulama, kalıcı SQLite saklama, metrik üretimi ve operasyon dashboardunu uçtan uca çalıştırır. Bir sonraki geliştirme aşaması alanınıza özgü veri bağlayıcıları, rol tabanlı erişim, raporlama ve model entegrasyonu için bu sağlam çekirdeği genişletir.

## Teslimat Kontrol Listesi

- Çalışan web arayüzü ve sağlık uç noktası
- Doğrulamalı REST API
- Kalıcı veri katmanı
- Otomatik testler
- Güvenli `.gitignore` ve kurulum dokümantasyonu
