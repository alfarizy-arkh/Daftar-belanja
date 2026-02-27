import backend
import logger
import datetime

def tampilkan_daftar(daftar):
    for i, item in enumerate(daftar, start=1):
        print(f" {i}. {item}")

def tambah_item_handler():
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    item = input(f"[{waktu}] Nama item: ")
    if item.strip() == "":
        print("Nama item tidak boleh kosong")
        logger.tulis_log(f"[{waktu}] Peringatan: input item kosong")
    else:
        pesan = backend.tambah_item(item)
        print(pesan)
        logger.tulis_log(f"[{waktu}] Menambah item: {item}")

def lihat_item_handler():
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    daftar = backend.semua_item()
    if not daftar:
        print("📭 Daftar belanja kosong.")
        logger.tulis_log(f"[{waktu}] Melihat daftar (kosong)")
    else:
        print("\n🛒 Daftar Belanja:")
        tampilkan_daftar(daftar)
        logger.tulis_log(f"[{waktu}] Melihat daftar item")

def hapus_item_handler():
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    daftar = backend.semua_item()
    if not daftar:
        print("📭 Tidak ada item untuk dihapus.")
        logger.tulis_log(f"[{waktu}] Mencoba hapus saat kosong")
        return
    for i, nama in enumerate(daftar, start=1):
        print(f" {i}. {nama}")
    try:
        no = int(input(f"[{waktu}] Nomor item yang akan dihapus: "))
        pesan = backend.hapus_item(no)
        print(pesan)
        logger.tulis_log(f"[{waktu}] Menghapus item nomor {no}")
    except ValueError:
        print("⚠️ Masukkan angka.")
        logger.tulis_log(f"[{waktu}] Error: input harus bukan angka")

def edit_item_handler():
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    daftar = backend.semua_item()
    if not daftar:
        print("📭 Tidak ada item untuk diedit.")
        logger.tulis_log(f"[{waktu}] Mencoba edit saat kosong")
        return
    tampilkan_daftar(daftar)
    try:
        no = int(input(f"[{waktu}] Nomor item yang akan diedit: "))
        nama_baru = input(f"[{waktu}] Nama baru: ")
        if nama_baru.strip() == "":
            print("⚠️ Nama baru tidak boleh kosong.")
            logger.tulis_log(f"[{waktu}] Peringatan: input edit kosong")
        else:
            pesan = backend.edit_item(no, nama_baru)
            print(pesan)
            logger.tulis_log(f"[{waktu}] Edit item nomor{no}menjadi{nama_baru}")
    except ValueError:
        print("⚠️ Masukkan angka.")
        logger.tulis_log(f"[{waktu}] Error: input edit bukan angka")

def cari_item_handler():
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    kata = input(f"[{waktu}] Masukkan kata kunci: ")
    if kata.strip() == "":
        print("Kata kunci tidak boleh kosong.")
        logger.tulis_log(f"[{waktu}] Peringatan: pencarian kosong")
    else:
        hasil = backend.cari_item(kata)
        if not hasil:
            print("📭 Tidak ada item yang cocok.")
            logger.tulis_log(f"[{waktu}] Pencarian '{kata}' tidak ditemukan")
        else:
            print("\n🔍 Hasil Pencarian:")
            tampilkan_daftar(hasil)
            logger.tulis_log(f"[{waktu}] Pencarian '{kata}' menemukan{len(hasil)}item")

def tampilkan_menu():
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n=== APLIKASI DAFTAR BELANJA - {waktu} ===")
    print("1. Tambah item")
    print("2. Lihat semua item")
    print("3. Hapus item")
    print("4. Edit item")
    print("5. Cari item")
    print("6. Keluar")

def main():
    logger.tulis_log("Program dimulai")
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ")
        if pilihan == '1':
            tambah_item_handler()
        elif pilihan == '2':
            lihat_item_handler()
        elif pilihan == '3':
            hapus_item_handler()
        elif pilihan == '4':
            edit_item_handler()
        elif pilihan == '5':
            cari_item_handler()
        elif pilihan == '6':
            print("👋 Sampai jumpa!")
            logger.tulis_log("Sampai jumpa")
            break
        else:
            print("⚠️ Pilihan tidak valid.")
            logger.tulis_log(f"Pilihan tidak valid: {pilihan}")

if __name__ == "__main__":
    main()