from flask import Flask, render_template, request
import requests
from datetime import datetime, timedelta # <--- TAMBAH TIMEDELTA

app = Flask(__name__)

# --- DATABASE KODE WILAYAH (Gunakan database lengkapmu yang terakhir) ---
# Saya persingkat di sini agar tidak kepanjangan, 
# TAPI JANGAN LUPA COPY PASTE DAFTAR KOTA LENGKAP YANG TADI KAMU PUNYA KE SINI
KODE_WILAYAH = {
     "jakarta pusat": "31.71.01.1001",
    "jakarta utara": "31.71.02.1001",
    "jakarta barat": "31.71.03.1001",
    "jakarta selatan": "31.71.04.1001",
    "jakarta timur": "31.71.05.1001",
    "kepulauan seribu": "31.71.06.1001",
    "tangerang": "36.71.01.1003",
    "tangerang selatan": "36.74.03.1001",
    "serang": "36.73.01.1001",
    "cilegon": "36.72.01.1001",
    "kab tangerang": "36.03.01.1001",
    "kab serang": "36.04.01.1001",
    "lebak": "36.02.01.1001",
    "pandeglang": "36.01.01.1001",
    "bandung": "32.73.01.1001",
    "bekasi": "32.75.01.1001",
    "depok": "32.76.01.1001",
    "bogor": "32.71.01.1001",
    "cimahi": "32.77.01.1001",
    "sukabumi": "32.72.01.1001",
    "tasikmalaya": "32.78.01.1001",
    "banjar": "32.79.01.1001",
    "bogor kab": "32.01.01.1001",
    "bekasi kab": "32.16.01.1001",
    "bandung kab": "32.04.01.1001",
    "bandung barat": "32.17.01.1001",
    "cianjur": "32.03.01.1001",
    "garut": "32.05.01.1001",
    "sumedang": "32.11.01.1001",
    "indramayu": "32.12.01.1001",
    "cirebon kab": "32.09.01.1001",
    "karawang": "32.15.01.1001",
    "purwakarta": "32.14.01.1001",
    "subang": "32.13.01.1001",
    "semarang": "33.74.01.1001",
    "surakarta": "33.72.01.1001",
    "salatiga": "33.73.01.1001",
    "magelang": "33.71.01.1001",
    "pekalongan": "33.75.01.1001",
    "tegal": "33.76.01.1001",
    "semarang kab": "33.22.01.1001",
    "banyumas": "33.02.01.1001",
    "cilacap": "33.01.01.1001",
    "kebumen": "33.05.01.1001",
    "purworejo": "33.06.01.1001",
    "wonosobo": "33.07.01.1001",
    "klaten": "33.10.01.1001",
    "boyolali": "33.09.01.1001",
    "sukoharjo": "33.11.01.1001",
    "sragen": "33.12.01.1001",
    "karanganyar": "33.13.01.1001",
    "pati": "33.18.01.1001",
    "kudus": "33.19.01.1001",
    "jepara": "33.20.01.1001",
    "yogyakarta": "34.71.01.1001",
    "sleman": "34.04.01.1001",
    "bantul": "34.02.01.1001",
    "kulon progo": "34.01.01.1001",
    "gunungkidul": "34.03.01.1001",
    "surabaya": "35.78.01.1001",
    "malang": "35.73.01.1001",
    "batu": "35.79.01.1001",
    "kediri": "35.71.01.1001",
    "blitar": "35.72.01.1001",
    "mojokerto": "35.74.01.1001",
    "pasuruan": "35.75.01.1001",
    "probolinggo": "35.76.01.1001",
    "madiun": "35.77.01.1001",
    "sidoarjo": "35.15.01.1001",
    "gresik": "35.25.01.1001",
    "jombang": "35.17.01.1001",
    "banyuwangi": "35.10.01.1001",
    "jember": "35.09.01.1001",
    "medan": "12.71.01.1001",
    "binjai": "12.75.01.1001",
    "padang": "13.71.01.1001",
    "bukittinggi": "13.75.01.1001",
    "pekanbaru": "14.71.01.1001",
    "dumai": "14.72.01.1001",
    "palembang": "16.71.01.1001",
    "lubuklinggau": "16.74.01.1001",
    "prabumulih": "16.73.01.1001",
    "bandar lampung": "18.71.01.1001",
    "metro": "18.72.01.1001",
    "pontianak": "61.71.01.1001",
    "singkawang": "61.72.01.1001",
    "banjarmasin": "63.71.01.1001",
    "banjarbaru": "63.72.01.1001",
    "palangkaraya": "62.71.01.1001",
    "samarinda": "64.72.01.1001",
    "balikpapan": "64.71.01.1001",
    "makassar": "73.71.01.1001",
    "parepare": "73.72.01.1001",
    "palopo": "73.73.01.1001",
    "manado": "71.71.01.1001",
    "bitung": "71.72.01.1001",
    "kendari": "74.71.01.1001",
    "gorontalo": "75.71.01.1001",
    "denpasar": "51.71.01.1001",
    "mataram": "52.71.01.1001",
    "bima": "52.72.01.1001",
    "kupang": "53.71.01.1001",
    "ambon": "81.71.01.1001",
    "ternate": "82.71.01.1001",
    "jayapura": "91.71.01.1001",
    "pamulang": "36.74.06.1001",
    "ciputat": "36.74.04.1001",
    "ciputat timur": "36.74.05.1001",
    "pondok aren": "36.74.03.1001",
    "serpong": "36.74.01.1001",
    "serpong utara": "36.74.02.1001",
    "setu": "36.74.07.1001",
    # --- JAKARTA SELATAN (DETAIL) ---
    "kebayoran lama": "31.74.05.1001",
    "kebayoran baru": "31.74.07.1001",
    "pesanggrahan": "31.74.10.1001",
    "cilandak": "31.74.06.1001",
    "mampang prapatan": "31.74.03.1001",
    "pancoran": "31.74.04.1001",
    "tebet": "31.74.01.1001",
    "setiabudi": "31.74.02.1001",
    "pasar minggu": "31.74.08.1001",
    "jagakarsa": "31.74.09.1001",
    # --- KOTA TANGERANG (AREA CILEDUG & SEKITARNYA) ---
    "ciledug": "36.71.06.1001",
    "larangan": "36.71.13.1001",
    "karang tengah": "36.71.12.1001",
    "pinang": "36.71.11.1001",
    "cipondoh": "36.71.05.1001",
    # --- PONDOK KACANG (Masuk Kec. Pondok Aren) ---
    "pondok kacang": "36.74.03.1001",
    "pondok kacang barat": "36.74.03.1001",
    "pondok kacang timur": "36.74.03.1001",
    "pondok aren": "36.74.03.1001", # Induknya
    "jurang mangu": "36.74.03.1001",
    # --- JOGLO (Masuk Kec. Kembangan, Jakbar) ---
    "joglo": "31.73.08.1001",
    "kembangan": "31.73.08.1001",
    "meruya": "31.73.08.1001",
    "meruya utara": "31.73.08.1001",
    "meruya selatan": "31.73.08.1001",
    "srengseng": "31.73.08.1001",
    # --- CIMONE (Masuk Kec. Karawaci, Tangerang) ---
    "cimone": "36.71.07.1001",
    "karawaci": "36.71.07.1001",
    "perumnas": "36.71.07.1001",
    "kelapa dua": "36.03.16.1001", # Dekat Karawaci tapi masuk Kab. Tangerang
    # --- PASAR KEMIS (Kab. Tangerang) ---
    "pasar kemis": "36.03.12.1001",
    "rajeg": "36.03.19.1001",
    "cikupa": "36.03.14.1001",
    "sepatan": "36.03.10.1001",
    "balaraja": "36.03.01.1001",
    # --- RAWA BELONG & SEKITARNYA (Jakbar) ---
    "rawa belong": "31.73.05.1001", # Masuk Kec. Kebon Jeruk
    "kebon jeruk": "31.73.05.1001", 
    "palmerah": "31.73.07.1001",    # Tetangga dekat
    "kemanggisan": "31.73.07.1001", # Area Binus
    "slipi": "31.73.07.1001",
    # --- CIPULIR (Masuk Kec. Kebayoran Lama) ---
    "cipulir": "31.74.05.1001",
    "seskoal": "31.74.05.1001",   # Patokan umum di sana
    "cidodol": "31.74.05.1001",   # Area perumahan dekat sana
    # --- GUNUNG KIDUL (DIY) ---
    "gunung kidul": "34.03.01.1001", # Pakai spasi
    "wonosari": "34.03.01.1001",     # Ibu kota kabupaten
    # --- WONOGIRI (Jawa Tengah) ---
    "wonogiri": "33.12.01.1001",
    # --- KAMPUS BUDI LUHUR (Petukangan/Pesanggrahan) ---
    "budi luhur": "31.74.10.1001",
    "petukangan": "31.74.10.1001",
    "pesanggrahan": "31.74.10.1001",
    # --- PROVINSI LAMPUNG ---
    "bandar lampung" : "18.71.01.1001",  # Tanjung Karang Pusat
    "metro": "18.72.01.1001",           # Metro Pusat
    "kalianda": "18.01.06.1001",        # Ibu kota Lampung Selatan
    "bakauheni": "18.01.21.2001",       # Area Pelabuhan (Penting buat pemudik)
    "pringsewu": "18.10.01.1001",       
    "kotabumi": "18.03.06.1001",        # Lampung Utara
    "liwa": "18.04.04.1001",            # Lampung Barat
    "krui": "18.13.09.1001",            # Pesisir Barat (Wisata Pantai/Surfing)
    "menggala": "18.05.02.1001",   
    "denpasar": "51.71.01.1001",      # Pusat Kota
    "kuta": "51.03.01.1001",          # Badung (Pantai Kuta)
    "ubud": "51.04.02.1001",          # Gianyar (Wisata Budaya)
    "nusa dua": "51.03.05.1001",      # Badung (Kawasan Hotel)
    "bedugul": "51.02.06.1001",       # Tabanan (Danau/Gunung)
    "kintamani": "51.06.04.1001",     # Bangli (Gunung Batur)
    "gilimanuk": "51.01.03.1001",     # Jembrana (Pelabuhan ke Jawa)
    "nusa penida": "51.05.04.1001",   # Klungkung (Pulau seberang)       # Tulang Bawang
    # --- SOLO / SURAKARTA (Jawa Tengah) ---
    "solo": "33.72.04.1001",          # Banjarsari (Pusat Kota/Stasiun Balapan)
    "surakarta": "33.72.04.1001",     # Sama dengan Solo
    "jebres": "33.72.03.1001",        # Area Kampus UNS
    "laweyan": "33.72.01.1001",       # Kampung Batik
    "adi soemarmo": "33.09.05.2001",  # Bandara (masuk Boyolali - Ngemplak)
    "boyolali": "33.09.11.1001",      # Boyolali Kota
    "karanganyar": "33.13.12.1001",   # Wisata Tawangmangu (Arah Gunung Lawu)
    "sukoharjo": "33.11.08.1001",     # Sukoharjo Kota
    "wonogiri": "33.12.12.1001",      # Dekat Waduk Gajah Mungkur

}

# --- FITUR CARI IKON PINTAR ---
def cari_ikon(deskripsi):
    d = deskripsi.lower()
    if "petir" in d: return "⛈️"
    if "lebat" in d: return "🌧️"
    if "hujan" in d: return "🌦️"
    if "gerimis" in d: return "🌧️"
    if "kabut" in d or "kabur" in d or "asap" in d: return "🌫️"
    if "cerah berawan" in d: return "⛅"
    if "berawan" in d or "mendung" in d: return "☁️"
    if "cerah" in d: return "☀️"
    return "🌥️"

# --- LOGIKA HITUNG RISIKO BANJIR ---
def hitung_risiko(data_list):
    skor = 0
    # Cek 6 jam ke depan
    for item in data_list[:6]:
        desc = item["weather_desc"].lower()
        if "petir" in desc or "lebat" in desc: skor += 25
        elif "sedang" in desc: skor += 15
        elif "hujan" in desc: skor += 5
    
    if skor > 100: skor = 100
    
    # skor = 90 # <--- Hapus baris ini jika sudah selesai testing "Bahaya"
    
    if skor >= 80: status = "BAHAYA"
    elif skor >= 50: status = "WASPADA"
    elif skor >= 20: status = "SIAGA"
    else: status = "AMAN"
    return skor, status

# --- BARU: PROSES PRAKIRAAN HARIAN (BESOK & LUSA) ---
def proses_harian(flat_cuaca):
    daily_groups = {}
    
    # 1. Kelompokkan data berdasarkan tanggal
    for item in flat_cuaca:
        dt = datetime.strptime(item["local_datetime"], "%Y-%m-%d %H:%M:%S")
        date_key = dt.strftime("%Y-%m-%d") # Contoh: "2024-01-01"
        
        if date_key not in daily_groups:
            daily_groups[date_key] = {"temps": [], "descs": [], "date_obj": dt}
        
        daily_groups[date_key]["temps"].append(float(item["t"]))
        daily_groups[date_key]["descs"].append(item["weather_desc"])
    
    # 2. Ambil data Besok dan Lusa
    hasil_harian = []
    now = datetime.now()
    target_dates = [
        (now + timedelta(days=1), "Besok"), # Besok
        (now + timedelta(days=2), "Lusa")   # Lusa
    ]

    for date_obj, label in target_dates:
        key = date_obj.strftime("%Y-%m-%d")
        if key in daily_groups:
            data = daily_groups[key]
            
            # Cari Suhu Min/Max
            min_temp = min(data["temps"])
            max_temp = max(data["temps"])
            
            # Tentukan Ikon Harian (Cari kondisi terburuk/paling dominan)
            gabungan_desc = " ".join(data["descs"])
            ikon = cari_ikon(gabungan_desc) # Pakai logika pintar kita tadi
            
            # Ambil satu deskripsi cuaca yang paling sering muncul atau siang hari
            # Untuk simpelnya, kita pakai deskripsi siang (index tengah)
            tengah = len(data["descs"]) // 2
            desc_text = data["descs"][tengah]

            hasil_harian.append({
                "label": label,
                "tanggal": date_obj.strftime("%d %b"),
                "ikon": ikon,
                "min": int(min_temp),
                "max": int(max_temp),
                "desc": desc_text
            })
            
    return hasil_harian

@app.route("/", methods=["GET", "POST"])
def index():
    hasil = []
    daily_forecast = [] # Variabel untuk data harian
    kota_terpilih = ""
    current_weather = None 
    risiko_banjir = 0
    status_banjir = "AMAN"
    
    if request.method == "POST":
        kota = request.form.get("kota", "").lower().strip()

        if kota in KODE_WILAYAH:
            kota_terpilih = kota.title()
            url = f"https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4={KODE_WILAYAH[kota]}"
            try:
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                
                cuaca_raw = []
                if isinstance(data, dict):
                    if "data" in data and isinstance(data["data"], list):
                        cuaca_raw = data["data"][0]["cuaca"]
                elif isinstance(data, list):
                    cuaca_raw = data[0]["cuaca"]
                
                flat_cuaca = []
                if cuaca_raw:
                    for item in cuaca_raw:
                        if isinstance(item, list): flat_cuaca.extend(item)
                        else: flat_cuaca.append(item)

                if flat_cuaca:
                    flat_cuaca.sort(key=lambda x: x["local_datetime"])
                    
                    # -- DATA JAM-JAMAN (HOURLY) --
                    parsed_data = []
                    future_data = []
                    now = datetime.now()
                    
                    for item in flat_cuaca:
                        dt = datetime.strptime(item["local_datetime"], "%Y-%m-%d %H:%M:%S")
                        future_data.append(item)
                        
                        ikon_cuaca = cari_ikon(item["weather_desc"])
                        parsed_data.append({
                            "tanggal": dt.strftime("%d %b %Y"),
                            "jam": dt.strftime("%H:%M"),
                            "cuaca": item["weather_desc"],
                            "ikon": ikon_cuaca,
                            "suhu": item["t"],
                            "angin": item["ws"] 
                        })
                        if len(parsed_data) >= 12: break # Batasi 12 jam ke depan
                    
                    if parsed_data:
                        current_weather = parsed_data[0]
                        hasil = parsed_data
                        risiko_banjir, status_banjir = hitung_risiko(future_data)
                        
                        # -- DATA HARIAN (DAILY) --
                        # Kirim semua data mentah ke fungsi proses_harian
                        daily_forecast = proses_harian(flat_cuaca)

            except Exception as e:
                print(f"ERROR: {e}")

    return render_template("index.html", 
                           hasil=hasil, 
                           current=current_weather, 
                           kota=kota_terpilih, 
                           risiko=risiko_banjir, 
                           status_banjir=status_banjir,
                           daily=daily_forecast) # <-- Kirim data daily ke HTML

if __name__ == "__main__":
    app.run(debug=True)