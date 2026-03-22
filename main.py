import datetime

daftar_transaksi = []

def tambah_transaksi():
    jenis_transaksi = input("Jenis (pemasukan/pengeluaran): ").lower()
    if jenis_transaksi != "pemasukan" and jenis_transaksi != "pengeluaran":
        print("Jenis tidak valid")
        return
    try:
        jumlah_transaksi = int(input("Jumlah: "))

    except:
         print("Jumlah harus angka woilah")
         return

    keterangan_transaksi = input("Keterangan: ")

    transaksi = {
        "tanggal": datetime.date.today().strftime("%d-%m-%Y"),
        "jenis": jenis_transaksi,
        "jumlah": jumlah_transaksi,
        "keterangan": keterangan_transaksi
    }

    daftar_transaksi.append(transaksi)
    print("Transaksi berhasil ditambahkan")

def lihat_transaksi():
    if len(daftar_transaksi) == 0:
        print("Belum ada transaksi")

    print("tanggal".ljust(15), "jenis".ljust(15), "jumlah".ljust(15), "keterangan")

    for transaksi in daftar_transaksi:
       tanggal = str(transaksi["tanggal"])
       jenis = str(transaksi["jenis"])
       jumlah = str(transaksi["jumlah"])
       keterangan = str(transaksi["keterangan"])

       print(tanggal.ljust(15), jenis.ljust(15), jumlah.ljust(15), keterangan)

def hitung_saldo():
    saldo = 0
    for transaksi in daftar_transaksi:
        if transaksi["jenis"] == "pemasukan":
            saldo += transaksi["jumlah"]
        else:
            saldo -= transaksi["jumlah"]
    print("Saldo saat ini:", saldo)

def menu():
    while True:
        print("\nMenu:")
        print("1. Tambah Transaksi")
        print("2. Lihat Transaksi")
        print("3. Lihat Saldo")
        print("4. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_transaksi()
        elif pilihan == "2":
            lihat_transaksi()
        elif pilihan == "3":
            hitung_saldo()
        elif pilihan == "4":
            print("Program selesai")
            break
        else:
            print("Pilihan salah")

menu()