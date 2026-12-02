import random

def daftar() :
    print("===== Daftar =====")
    nama = str(input("nama kamu: ")).strip()
    password = str(input("password kamu: ")).strip()
    if nama == "" or password == "":
        print("Nama dan password tidak boleh kosong\n")
        return False
    else:
        print(f"Daftar berhasil. Selamat datang, {nama}\n")
        return True

def menu() :
    print("====== SISTEM PERPUSTAKAAN (update) =====")
    print("1. cari buku")
    print("2. pinjam buku")
    print("3. kembalikan buku dan hitung denda")
    print("4. Tambah buku baru")
    print("5. Ubah buku")
    print("6. hapus buku")
    print("0. keluar")

def buku_cerita() :
    print("- ultraman")
    print("- sangkuriang")
    print("- marsha and the bear")
    print("Lain-lain\n")

def buku_pendidikan() :
    print("- IPAS")
    print("- matematika")
    print("- bahasa indonesia")
    print("- PKN")
    print("Lain-lain\n")

def buku_berita() :
    print("- pemberitahuan politik")
    print("- 5 fakta menarik ")
    print("- HOT news")
    print("- berita acara")
    print("Lain-lain\n")

def buku_lingkungan() :
    print("- Hidup lingkungan dan nyaman")
    print("- jenis-jenis hewan dan tumbuhan")
    print("- Hidup Alami")
    print("Lain-lain\n")

def buku_horror() :
    print("- makhluk kuntilanak")
    print("- sosmed killer")
    print("- Ambalabu")
    print("- freddy fazbear HOR HOR")
    print("Lain-lain\n")

buku_tersedia = [
    "ultraman",
    "marsha and the bear",
    "ipas",
    "bahasa indonesia",
    "pemberitahuan politik",
    "5 fakta menarik",
    "berita acara",
    "hidup lingkungan dan nyaman",
    "jenis-jenis hewan dan tumbuhan",
    "hidup alami",
    "makhluk kuntilanak",
    "sosmed killer",
    "freddy fazbear hor hor",
    "ambalabu",
    "matematika",
    "pkn",
    "hot news",
    "sangkuriang",
]
def buku_tambah() :
    print("====== Tambah Judul ======")
    judul = input("kamu buat judul apa: ").strip().lower()
    if judul == "":
        print("buku ini jangan kosong\n")
        return
    for item in buku_tersedia :
        if item.lower() == judul.lower():
            print("buku itu sudah ada\n")
            return
    if judul not in buku_tersedia :
        buku_tersedia.append(judul)
        print(f"berhasil, buku {judul} anda tersedia di perpustakaan\n")

while True:
    if daftar():
        break

while True:
    menu()
    pilih = input("Kamu pilih yang mana (0-6): ").strip()

    if pilih == "0":
        print("Program selesai. Sampai jumpa!")
        break

    elif pilih == "1":
        cari = input("Cari buku mana (all/cerita/pendidikan/berita/lingkungan/horror): ").strip().lower()
        print(" Search :")
        if cari in ("cerita"):
            buku_cerita()
            continue
        elif cari in("all") :
            for b in buku_tersedia :
                print("- ", b)
            print("Lain-lain\n")
            continue
        elif cari in ("pendidikan"):
            buku_pendidikan()
            continue
        elif cari in ("berita"):
            buku_berita()
            continue
        elif cari in ("lingkungan"):
            buku_lingkungan()
            continue
        elif cari in ("horror"):
            buku_horror()
            continue
        else :
            print("belum ditemukan\n")

    elif pilih == "2" :
        pinjam = input("pinjam buku mana yang sesuai di search ini: ").strip().lower()
        buku_tersedia
        status = random.choice(["tersedia", "dipinjam"])
        if pinjam in buku_tersedia :
            if status == "tersedia" :
                print(f"berhasil, anda pinjam buku berjudul {pinjam}\n")
            else :
                print("buku ini telah dipinjam sama orang lain\n")
        else :
            print("belum ditemukan")

    elif pilih == "3" :
        print("===== Pengembalikan Buku =====")
        Buku = input("judul apa yang tadi kamu ambil: ")
        waktu = int(input("mau pengembaliannya kapan (hari): "))
        kondisi = input("apakah kondisi buku (bagus/robek/rusak): ").strip().lower()
        total = 0
        if waktu >50 :
            denda = 10000
            total += denda
            uang = total
            print("anda bayar denda seharga Rp 10000")
        elif waktu > 20 :
            denda = 2000
            total += denda
            uang = total
            print("anda bayar denda seharga Rp 2000")
        else :
            print("anda pengembalian tepat waktu")

        if kondisi in ("bagus") :
            print("kondisi buku anda bagus, tidak perlu bayar denda")
        if kondisi in ("robek") :
            denda = 15000
            total += denda
            uang = total
            print("buku anda robek dan harus bayar denda Rp 15000")
        if kondisi in ("rusak") :
            denda = 25000
            total += denda
            uang = total
            print("buku anda rusak dan harus bayar denda Rp 25000")
        if waktu <= 20 and kondisi in ("bagus") :
            print("Anda pengembalian waktu yang tepat dan dan bagus\n")
        else :
            print("===========================================")
            print(f"pembayaran denda anda seharga Rp {uang} ")
            bayar = int(input("masukan bayaran kamu: "))
            if bayar < uang :
                print("duit anda kurang\n") 
            else :
                bayar -= uang
                print(f"anda berhasil memasuki bayar denda dan sisanya {bayar}\n")

    elif pilih =="4" :
        buku_tambah()

    elif pilih == "5" :
        lama = input("judul buku sebelumnya: ").strip().lower()
        ketemu = False
        for i, judul in enumerate(buku_tersedia) :
            if judul.lower() == lama:
                baru = input("judul baru: ").strip().lower()
                if baru == "":
                    print("judul baru tidak boleh kosong\n")
                else:
                    buku_tersedia[i] = baru
                    print(f"judul berhasil diubah menjadi {baru}\n")
                ketemu = True
                break

        if not ketemu:
            print("buku anda belum ditemukan\n")

    elif pilih == "6" :
        hapus = input("buku apa yang kamu hapus: ").strip().lower()
        ketemu = False
        for i, judul in enumerate(buku_tersedia) :
            if judul.lower() == hapus :
                buku_tersedia.pop(i)
                print(f"buku {judul} anda berhasil dihapus")
                ketemu = True
            elif judul == "":
                print("buku itu tidak boleh kosong")
            
    else :
        print("pilihan ada tidak valid\n")
        continue
