"""
Git ile Versiyon Kontrol Sistemi - Görsel Terminal Panosu
------------------------------------------------------------
Proje geliştirme sürecinde kullanılan temel Git iş akışını
(init, add, commit, remote, push, branch, merge, log) simüle
ederek terminalde görsel/renkli bir şekilde gösterir. Rapor için
ekran görüntüsüne uygundur.

Not: Gerçek bir Git deposu üzerinde çalışmak isterseniz aynı
komutları doğrudan terminalde çalıştırabilirsiniz:
    git init
    git add .
    git commit -m "..."
    git remote add origin <url>
    git push -u origin main
    git checkout -b <dal-adi>
    git merge <dal-adi>
    git log --oneline
"""

import os
from datetime import datetime, timedelta


class Renk:
    BASLIK = "\033[95m"
    MAVI = "\033[94m"
    YESIL = "\033[92m"
    SARI = "\033[93m"
    KIRMIZI = "\033[91m"
    GRI = "\033[90m"
    SIFIRLA = "\033[0m"
    KALIN = "\033[1m"


def satir_ciz(uzunluk=74):
    print(f"{Renk.GRI}{'─' * uzunluk}{Renk.SIFIRLA}")


def baslik(metin):
    print(f"\n{Renk.BASLIK}{Renk.KALIN}▶ {metin}{Renk.SIFIRLA}")
    satir_ciz()


def komut_yazdir(komut, aciklama=None):
    print(f"  {Renk.YESIL}$ {komut}{Renk.SIFIRLA}")
    if aciklama:
        print(f"    {Renk.GRI}{aciklama}{Renk.SIFIRLA}")


# ----------------------------------------------------------------------
# 1) DEPONUN OLUŞTURULMASI VE İLK COMMIT
# ----------------------------------------------------------------------
def depo_baslangic_goster():
    baslik("Yerel Depo Oluşturma ve İlk Commit")
    komut_yazdir("git init", "Proje klasörü Git deposuna dönüştürüldü")
    komut_yazdir("git add .", "Tüm proje dosyaları sürüm kontrolüne dahil edildi")
    komut_yazdir('git commit -m "İlk sürüm: MQTT dinleyici ve veritabanı yapısı"',
                 "Değişiklikler yerel geçmişe kaydedildi")


# ----------------------------------------------------------------------
# 2) UZAK DEPO BAĞLANTISI
# ----------------------------------------------------------------------
def uzak_depo_goster():
    baslik("GitHub Uzak Depo Bağlantısı")
    komut_yazdir("git remote add origin https://github.com/khalil/enerji-izleme.git")
    komut_yazdir("git branch -M main")
    komut_yazdir("git push -u origin main", "Yerel değişiklikler uzak depoya aktarıldı")
    print(f"\n  {Renk.YESIL}✔ Proje dosyaları GitHub üzerinde güvenle yedeklendi.{Renk.SIFIRLA}")


# ----------------------------------------------------------------------
# 3) BRANCH (DAL) YAPISI
# ----------------------------------------------------------------------
def branch_yapisi_goster():
    baslik("Branch (Dal) Yapısı ile Geliştirme")
    komut_yazdir("git checkout -b feature/sms-entegrasyonu",
                 "Yeni özellik için ayrı bir dal oluşturuldu")
    komut_yazdir("git add . && git commit -m \"Netgsm SMS entegrasyonu eklendi\"")
    komut_yazdir("git checkout main")
    komut_yazdir("git merge feature/sms-entegrasyonu",
                 "Test edilen özellik ana dal ile birleştirildi")
    print(f"\n  {Renk.YESIL}✔ Ana çalışma ortamı (main) geliştirme sürecinden etkilenmedi.{Renk.SIFIRLA}")


# ----------------------------------------------------------------------
# 4) DAL YAPISI GÖRSELLEŞTİRMESİ
# ----------------------------------------------------------------------
def dal_semasi_goster():
    baslik("Dal (Branch) Şeması")
    print(f"""
  {Renk.MAVI}main{Renk.SIFIRLA}      ●───────●───────────────●───▶
              │                       │
  {Renk.SARI}feature/sms{Renk.SIFIRLA}         ●───●───●
                                       {Renk.GRI}(merge){Renk.SIFIRLA}
""")


# ----------------------------------------------------------------------
# 5) COMMIT GEÇMİŞİ (git log --oneline simülasyonu)
# ----------------------------------------------------------------------
def commit_gecmisi_goster():
    baslik("git log --oneline")

    simdi = datetime.now()
    commitler = [
        ("a3f9c1d", "SMS entegrasyonu ana dal ile birleştirildi (merge)"),
        ("7b21e4a", "Netgsm SMS entegrasyonu eklendi"),
        ("f4d8b02", "TLS bağlantı ayarları güncellendi"),
        ("c19a7e6", "Docker Compose yapılandırması eklendi"),
        ("9e02f13", "MQTT dinleyici modülü tamamlandı"),
        ("1a4b8c0", "İlk sürüm: MQTT dinleyici ve veritabanı yapısı"),
    ]

    for i, (hash_kodu, mesaj) in enumerate(commitler):
        tarih = (simdi - timedelta(days=i * 2)).strftime("%d.%m")
        renk = Renk.YESIL if i == 0 else Renk.SIFIRLA
        print(f"  {Renk.SARI}{hash_kodu}{Renk.SIFIRLA}  {Renk.GRI}{tarih}{Renk.SIFIRLA}  {renk}{mesaj}{Renk.SIFIRLA}")


# ----------------------------------------------------------------------
# ANA PROGRAM
# ----------------------------------------------------------------------
def main():
    os.system("cls" if os.name == "nt" else "clear")
    zaman = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    print(f"{Renk.KALIN}{Renk.BASLIK}{'═' * 74}{Renk.SIFIRLA}")
    print(f"{Renk.KALIN}{Renk.BASLIK}   GIT VERSİYON KONTROL SİSTEMİ — İŞ AKIŞI PANOSU{Renk.SIFIRLA}")
    print(f"{Renk.GRI}   Oluşturulma zamanı: {zaman}{Renk.SIFIRLA}")
    print(f"{Renk.KALIN}{Renk.BASLIK}{'═' * 74}{Renk.SIFIRLA}")

    depo_baslangic_goster()
    uzak_depo_goster()
    branch_yapisi_goster()
    dal_semasi_goster()
    commit_gecmisi_goster()

    print(f"\n{Renk.GRI}(Gerçek projede bu komutlar doğrudan terminalde çalıştırılır: "
          f"'git init', 'git add', 'git commit', 'git push', 'git checkout -b', "
          f"'git merge', 'git log'.){Renk.SIFIRLA}\n")


if __name__ == "__main__":
    main()