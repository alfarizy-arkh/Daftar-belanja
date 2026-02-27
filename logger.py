import datetime

LOG_FILE = "aplikasi.log"

def tulis_log(pesan):
    with open(LOG_FILE, "a", encoding="utf-8")as f:
        waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{waktu}]{pesan}\n")