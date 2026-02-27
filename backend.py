import database
from database import baca_data, tulis_data

def tambah_item(nama_item):
    """Menambahkan item baru ke daftar."""
    data = baca_data()   # ✅ typo diperbaiki
    data.append(nama_item)
    tulis_data(data)
    return f"✅ '{nama_item}' berhasil ditambahkan."

def semua_item():
    """Mengembalikan semua item"""
    return baca_data()

def hapus_item(nomor):
    """Menghapus item berdasarkan nomor urut (1 = item pertama)."""
    data = baca_data()

    if 1 <= nomor <= len(data):
        item_hapus = data.pop(nomor - 1)
        tulis_data(data)
        return f"❌ '{item_hapus}' dihapus."
    else:
        return "nomor tidak valid "
def edit_item(no, nama_baru):
              """mengedit item pada nomor urut tertentu"""
              daftar = database.baca_data()
              if 1 <= no <= len(daftar):
                  item_lama = daftar[no - 1]
                  daftar[no - 1] = nama_baru 
                  database.tulis_data(daftar)
                  return f" '{item_lama}'diubah menjadi '{nama_baru}'."
              else:
                   return"nomor tidak valid."
def cari_item(kata_kunci):
    """mengembalikan daftar item yang mengandung kata kunci"""
    daftar = database.baca_data()
    hasil = [item for item in daftar if kata_kunci.lower() in item.lower()]
    return hasil
    
