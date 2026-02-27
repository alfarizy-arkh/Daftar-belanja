import json
import os
NAMA_FILE = "data-belanja.json"

def baca_data():
    try:
        
        """Mengembalikan datafile. Jika file tidak ada, kembalikan list kosong."""
        if os.path.exists(NAMA_FILE):
            with open(NAMA_FILE,"r")as file:
                return json.load(file)
        return[]
    except json.JSONDcodeError:
        print ("file data rusak. membuat data baru.")
        return[]
    
def tulis_data(data):
    try:
        """Menyimpan data ke file"""
        with open(NAMA_FILE,"w")as file:
            json.dump(data, file, indent=4)
    except Exception as e:
        print(f"gagal menyimpan data: {e}")