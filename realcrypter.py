import os
import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess

ANAHTAR = 123

def dosya_sec():
    dosya_yolu = filedialog.askopenfilename(
        title="Dosya Seçin",
        filetypes=[("Desteklenen Dosyalar (*.exe, *.dat)", "*.exe;*.dat"), ("Tüm Dosyalar", "*.*")]
    )
    if dosya_yolu:
        entry_dosya_yolu.delete(0, tk.END)
        entry_dosya_yolu.insert(0, dosya_yolu)
        dosya_adi = os.path.basename(dosya_yolu)
        lbl_durum.config(text=f"Seçilen: {dosya_adi}", fg="blue")

def calistir():
    dosya_yolu = entry_dosya_yolu.get()
    secilen_mod = var_mod.get()
    
    if not dosya_yolu or not os.path.exists(dosya_yolu):
        messagebox.showerror("Hata", "Lütfen geçerli bir dosya seçin!")
        return

    # --- 1. MOD: ŞİFRELEME (BUILDER) ---
    if secilen_mod == 1:
        if not dosya_yolu.endswith(".exe"):
            messagebox.showerror("Hata", "Şifrelemek için lütfen bir .exe dosyası seçin!")
            return
        
        try:
            orijinal_dosya_adi = os.path.basename(dosya_yolu)
            lbl_durum.config(text="Şifreleniyor...", fg="orange")
            root.update()

            with open(dosya_yolu, "rb") as f:
                orijinal_baytlar = f.read()

            sifreli_baytlar = bytearray()
            for bayt in orijinal_baytlar:
                sifreli_baytlar.append(bayt ^ ANAHTAR)

            cikti_adi = f"sifreli_{orijinal_dosya_adi}.dat"
            with open(cikti_adi, "wb") as f:
                f.write(sifreli_baytlar)

            lbl_durum.config(text=f"✔ Başarılı: {cikti_adi} oluşturuldu.", fg="green")
            messagebox.showinfo("Başarılı", f"Dosya başarıyla şifrelendi!\nOluşan Dosya: {cikti_adi}")
        
        except Exception as e:
            messagebox.showerror("Hata", f"Şifreleme hatası: {str(e)}")

    # --- 2. MOD: ŞİFRE ÇÖZME (STUB) ---
    elif secilen_mod == 2:
        if not dosya_yolu.endswith(".dat"):
            messagebox.showerror("Hata", "Şifre çözmek için lütfen '.dat' uzantılı şifreli dosyayı seçin!")
            return
        
        try:
            lbl_durum.config(text="Şifre çözülüyor ve çalıştırılıyor...", fg="orange")
            root.update()

            with open(dosya_yolu, "rb") as f:
                sifreli_baytlar = f.read()

            cozulmus_baytlar = bytearray()
            for bayt in sifreli_baytlar:
                cozulmus_baytlar.append(bayt ^ ANAHTAR)

            dosya_adi = os.path.basename(dosya_yolu)
            orijinal_adi = dosya_adi.replace("sifreli_", "").replace(".dat", "")
            if not orijinal_adi.endswith(".exe"):
                orijinal_adi += ".exe"

            gecici_exe = f"cozulmus_{orijinal_adi}"

            with open(gecici_exe, "wb") as f:
                f.write(cozulmus_baytlar)

            lbl_durum.config(text="✔ Program çalışıyor...", fg="green")
            root.update()
            
            subprocess.run([gecici_exe])

            if os.path.exists(gecici_exe):
                os.remove(gecici_exe)
            
            lbl_durum.config(text="✔ Program kapandı, geçici dosya silindi.", fg="gray")

        except Exception as e:
            messagebox.showerror("Hata", f"Şifre çözme hatası: {str(e)}")

def mod_degisti():
    if var_mod.get() == 1:
        btn_islem.config(text="DOSYAYI ŞİFRELE (BUILD)", bg="#4CAF50")
        lbl_durum.config(text="Lütfen şifrelemek için bir .exe dosyası seçin.", fg="gray")
    else:
        btn_islem.config(text="ŞİFREYİ ÇÖZ VE ÇALIŞTIR (STUB)", bg="#FF9800")
        lbl_durum.config(text="Lütfen çözmek için bir .dat dosyası seçin.", fg="gray")


# --- ARAYÜZ (GUI) TASARIMI ---
root = tk.Tk()
root.title("REALWHITEHATHACKER12 - All-in-One Crypter")

# Çökmeyi önlemek için geometry satırını esnek bıraktık, pack elemanlarına göre kendi açılacak
root.minsize(500, 280)

# Başlık
lbl_baslik = tk.Label(root, text="XOR Crypter Toolkit v2.0", font=("Arial", 14, "bold"))
lbl_baslik.pack(pady=10)

# Mod Seçimi
var_mod = tk.IntVar(value=1)
frame_mod = tk.Frame(root)
frame_mod.pack(pady=5)

rb_sifrele = tk.Radiobutton(frame_mod, text="Şifreleme Modu", variable=var_mod, value=1, command=mod_degisti, font=("Arial", 10, "bold"))
rb_sifrele.pack(side="left", padx=10)

rb_coz = tk.Radiobutton(frame_mod, text="Şifre Çözme Modu", variable=var_mod, value=2, command=mod_degisti, font=("Arial", 10, "bold"))
rb_coz.pack(side="left", padx=10)

# Dosya Seçme Alanı
frame_secim = tk.Frame(root)
frame_secim.pack(pady=10, padx=10, fill="x")

entry_dosya_yolu = tk.Entry(frame_secim, font=("Arial", 10), width=35)
entry_dosya_yolu.pack(side="left", padx=5, ipady=4)

btn_gözat = tk.Button(frame_secim, text="Dosya Seç", command=dosya_sec, bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
btn_gözat.pack(side="left", padx=5)

# Durum Bilgisi
lbl_durum = tk.Label(root, text="Lütfen şifrelemek için bir .exe dosyası seçin.", font=("Arial", 10, "italic"), fg="gray")
lbl_durum.pack(pady=10)

# Ana İşlem Butonu
btn_islem = tk.Button(root, text="DOSYAYI ŞİFRELE (BUILD)", command=calistir, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=30)
btn_islem.pack(pady=10)

root.mainloop()