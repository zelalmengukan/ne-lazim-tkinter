# ne-lazim-tkinter
Python ve Tkinter ile geliştirilmiş, kategori bazlı ürün ve son kullanma tarihi (SKT) takip masaüstü uygulaması.

# 🛒 Ne Lazım?

ürünlerin son kullanma tarihlerini (SKT) kategorilere göre düzenleyen ve yaklaşan tarihleri anlık olarak takip eden masaüstü uygulaması.

### ✨ Neler Yapabilirsin?

* **Kategorilere Göre Düzen** *Meyve/Sebze, Temizlik, Donmuş Gıda, Gıda* ve *Not Al* başlıkları altında tüm ihtiyaçlarını ayrı ayrı listele.
* **Akıllı Tarih Takibi:** Girilen son kullanma tarihine göre kalan gün sayısını otomatik hesaplar ve ürünleri durumuna göre ayırır:
  * ✅ **Süresi Var** — Tüketim için 3 günden fazla süresi olanlar
  * ⚠️ **Son 3 Gün** — Tarihi yaklaşan, öncelikli tüketilmesi gerekenler
  * ❌ **Süresi Geçmiş** — Tarihi dolmuş ürünler
* **Tek Tıkla Filtreleme:** Listeyi durumuna göre (*Tümü, Tarihi Geçenler, Son 3 Gün, Süresi Var*) anında filtrele.
* **Hatasız Veri Girişi:** `GG.AA.YYYY` tarih formatı kontrolü ile yanlış girişleri önler, filtrelenmiş listeden bile seçili ürünü güvenle siler.

---

### 🛠️ Kullanılan Teknolojiler

`Python` • `Tkinter` • `datetime`
