from tkinter import *
from tkinter import messagebox
from datetime import datetime

veri = {}

anasayfa = Tk()
anasayfa.geometry("500x500")
anasayfa.resizable(False, False)
anasayfa.title("Ne Lazım ?")
anasayfa.configure(bg="#483C32")

Label(anasayfa, text="Lütfen Kategori Seçiniz:", fg="#f5deb3", bg="#483C32",
      font=("arial", 18, "bold")).place(x=100, y=50)

liste = Listbox(anasayfa, height=6, width=40)
liste.place(x=120, y=100)

kategoriler = ["Meyve/Sebze", "Temizlik", "Donmuş Gıda", "Gıda", "Not Al"]
for i in range(len(kategoriler)):
    liste.insert(i, kategoriler[i])


def kategori_kontrol():
    secim = liste.curselection()
    if not secim:
        messagebox.showwarning("Uyarı", "Lütfen önce bir kategori seçin!")
        return None
    return kategoriler[secim[0]]


def urun_ekleme():
    secilen_kategori = kategori_kontrol()
    if secilen_kategori is None:
        return

    yeni_sayfa = Toplevel()
    yeni_sayfa.geometry("600x650")
    yeni_sayfa.title(f"Ürün Kaydetme  {secilen_kategori}")
    yeni_sayfa.configure(bg="#483C32")

    Label(yeni_sayfa, text=f"Kategori: {secilen_kategori}", fg="#f5deb3", bg="#483C32",
          font=("arial", 14, "bold")).place(x=20, y=20)

    Label(yeni_sayfa, text="Ürün Adı:", fg="#f5deb3", bg="#483C32",
          font=("arial", 14, "bold")).place(x=20, y=60)
    ad_entry = Entry(yeni_sayfa, width=30)
    ad_entry.place(x=180, y=65)

    Label(yeni_sayfa, text="Son Kullanma Tarihi (GG.AA.YYYY):", fg="#f5deb3", bg="#483C32",
          font=("arial", 14, "bold")).place(x=20, y=100)
    tarih_entry = Entry(yeni_sayfa, width=30)
    tarih_entry.place(x=180, y=130)

    filtre_var = StringVar(value="tumu")  

    Label(yeni_sayfa, text="Filtrele:", fg="#f5deb3", bg="#483C32",
          font=("arial", 12, "bold")).place(x=20, y=200)

    gorunur_indeksler = []

    def listeyi_guncelle():
        gorunur_indeksler.clear()
        urun_listesi.delete(0, END)
        urunler = veri.get(secilen_kategori, [])
        bugun = datetime.now()
        secili_filtre = filtre_var.get()

        for idx, urun in enumerate(urunler):
            ad = urun["ad"]
            skt_str = urun["skt"]
            kalan_gun = None

            try:
                skt_tarihi = datetime.strptime(skt_str, "%d.%m.%Y")
                kalan_gun = (skt_tarihi - bugun).days + 1  # Tam gün hesabı

                if kalan_gun < 0:
                    durum = "SÜRESİ GEÇMİŞ ❌"
                    kategori_durum = "gecmis"
                elif kalan_gun <= 3:
                    durum = f"SON {kalan_gun} GÜN ⚠️"
                    kategori_durum = "kritik"
                else:
                    durum = f"{kalan_gun} gün kaldı ✅"
                    kategori_durum = "normal"
            except ValueError:
                durum = "Tarih hatalı"
                kategori_durum = "hatali"

            if secili_filtre == "tumu":
                pass
            elif secili_filtre == "gecmis" and kategori_durum != "gecmis":
                continue
            elif secili_filtre == "kritik" and kategori_durum != "kritik":
                continue
            elif secili_filtre == "normal" and kategori_durum != "normal":
                continue

            urun_listesi.insert(END, f"{ad}  -  SKT: {skt_str}  -  {durum}")
            gorunur_indeksler.append(idx)

    
    radiobuton_tumu = Radiobutton(yeni_sayfa, text="Tümü", variable=filtre_var, value="tumu",
                          command=listeyi_guncelle, bg="#483C32", fg="#f5deb3",
                          selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobuton_tumu.place(x=100, y=200)

    radiobuton_gecmis = Radiobutton(yeni_sayfa, text="Tarihi Geçenler", variable=filtre_var, value="gecmis",
                            command=listeyi_guncelle, bg="#483C32", fg="#f5deb3",
                            selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobuton_gecmis.place(x=170, y=200)

    radiobuton_kritik = Radiobutton(yeni_sayfa, text="Son 3 Gün", variable=filtre_var, value="kritik",
                            command=listeyi_guncelle, bg="#483C32", fg="#f5deb3",
                            selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobuton_kritik.place(x=300, y=200)

    radiobuton_normal = Radiobutton(yeni_sayfa, text="Süresi Var", variable=filtre_var, value="normal",
                            command=listeyi_guncelle, bg="#483C32", fg="#f5deb3",
                            selectcolor="#483C32", activebackground="#483C32", activeforeground="#f5deb3")
    radiobuton_normal.place(x=400, y=200)

    
    urun_listesi = Listbox(yeni_sayfa, width=70, height=15)
    urun_listesi.place(x=20, y=240)

    def urun_kaydet():
        ad = ad_entry.get().strip()
        tarih = tarih_entry.get().strip()

        if not ad or not tarih:
            messagebox.showwarning("Uyarı", "Lütfen ürün adı ve tarihi girin!")
            return

        try:
            datetime.strptime(tarih, "%d.%m.%Y")
        except ValueError:
            messagebox.showerror("Hata", "Tarihi GG.AA.YYYY formatında girin. Örn: 25.12.2026")
            return

        if secilen_kategori not in veri:
            veri[secilen_kategori] = []

        veri[secilen_kategori].append({"ad": ad, "skt": tarih})

        ad_entry.delete(0, END)
        tarih_entry.delete(0, END)
        listeyi_guncelle()

    def urun_sil():
        secim = urun_listesi.curselection()
        if not secim:
            messagebox.showwarning("Uyarı", "Silmek için listeden bir ürün seçin!")
            return

        
        liste_indeksi = secim[0]
        gercek_indeks = gorunur_indeksler[liste_indeksi]

        del veri[secilen_kategori][gercek_indeks]
        listeyi_guncelle()

    Button(yeni_sayfa, text="Kaydet", command=urun_kaydet, bg="#f5deb3").place(x=180, y=165)
    Button(yeni_sayfa, text="Seçileni Sil", command=urun_sil, bg="#f5deb3").place(x=280, y=165)

    listeyi_guncelle()


Button(anasayfa, text="Devam Et", command=urun_ekleme).place(x=210, y=230)
Button(anasayfa, text="Çıkış", command=anasayfa.destroy).place(x=220, y=270)

anasayfa.mainloop()
