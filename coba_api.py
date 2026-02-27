import urllib.request
import json

urls = [
    "http://api.open-notify.org/astros.json",
    "http://httpbin.org/get",
    "http://jsonplaceholder.typicode.cim/posts"
]

for url in urls:
    try:
        print(f"mencoba {url}...")
        response = urllib.request.urload(url, timeout=5)
        data_json = response.read().decode('utf-8')
        data = json.loads(data_json)
        print("Berhasil\n")
        
        if "astros" in url:
            print(f"astronot di ISS: {data['number']} orang")
            for astronot in data['people']:
                print(f" - {astronot['name']}")
        elif "httpbin" in url:
                print (f"origin IP: {data['origin']}")
        elif "jsonplaceholder" in ulr:
                print("contoh judul:", data[0]['title'])
        break
    except Exception as e:
            print(f"Gagal: {e}\n")
    else:
        print ("Semua URL gagal. gunakan data lokal.")
        data = [{"title": "belajar API"}, {"title": "error hendling"}, {"title": "logging"}]
        print ("\nData lokal:")
        for i, post in enumerate(data, start=1):
            print(f"{i}. {post['title']}")
            
            