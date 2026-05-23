import streamlit as st
import requests

# Mengatur konfigurasi halaman
st.set_page_config(page_title="Info Cuaca Real-Time", page_icon="☀️", layout="centered")

st.title("☀️ Aplikasi Cek Cuaca Real-Time")
st.write("Cek kondisi cuaca di berbagai kota tanpa ribet urus API Key!")

# Input dari Pengguna
kota = st.text_input("Masukkan nama kota (contoh: Jakarta, Tokyo, London):", placeholder="Ketik nama kota di sini...")

if st.button("Cari Cuaca", type="primary"):
    if kota:
        # Menggunakan Open-Meteo & Geocoding API (Gratis, tanpa API Key, tanpa nunggu)
        # Langkah 1: Cari koordinat (Latitude & Longitude) berdasarkan nama kota
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={kota}&count=1&language=id&format=json"
        
        try:
            geo_respons = requests.get(geo_url).json()
            
            if 'results' in geo_respons and len(geo_respons['results']) > 0:
                lokasi = geo_respons['results'][0]
                lat = lokasi['latitude']
                lon = lokasi['longitude']
                nama_kota = lokasi['name']
                negara = lokasi.get('country', '')

                # Langkah 2: Ambil data cuaca berdasarkan koordinat tersebut
                cuaca_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
                cuaca_respons = requests.get(cuaca_url).json()
                
                cuaca_sekarang = cuaca_respons['current_weather']
                suhu = cuaca_sekarang['temperature']
                kecepatan_angin = cuaca_sekarang['windspeed']
                
                # Menampilkan Hasil
                st.markdown("---")
                st.subheader(f"📍 {nama_kota}, {negara}")
                
                kolom1, kolom2 = st.columns(2)
                with kolom1:
                    st.metric(label="Suhu Saat Ini", value=f"{suhu} °C")
                with kolom2:
                    st.metric(label="Kecepatan Angin", value=f"{kecepatan_angin} km/jam")
                st.markdown("---")
            else:
                st.error("❌ Kota tidak ditemukan. Coba cek kembali ejaannya!")
                
        except Exception as e:
            st.error("⚠️ Terjadi kesalahan koneksi. Silakan coba lagi.")
    else:
        st.warning("⚠️ Silakan masukkan nama kota terlebih dahulu!")