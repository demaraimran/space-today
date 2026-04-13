import os
from flask import Flask, render_template
import requests
from dotenv import load_dotenv

# Memuat variabel dari file .env
load_dotenv()

app = Flask(__name__)

# Ambil API Key dari .env, kalau tidak ada pakai DEMO_KEY sebagai cadangan
NASA_API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY")

# Endpoint 1: NASA APOD (Home)
@app.route('/')
def home():
    # Menggunakan f-string supaya API Key masuk ke URL secara otomatis
    url = f"https://api.nasa.gov/planetary/apod?api_key={NASA_API_KEY}"
    
    try:
        response = requests.get(url, timeout=30)
        
        # DEBUG: Cek di terminal apakah sukses atau limit
        print("=== NASA RESPONSE ===")
        print(f"Status: {response.status_code}")
        
        data = response.json()
        return render_template('index.html', data=data)
        
    except Exception as e:
        return f"Error NASA: {str(e)}"

# Endpoint 2: ISS Tracker
@app.route('/iss')
def iss():
    url = "https://api.wheretheiss.at/v1/satellites/25544"
    try:
        response = requests.get(url, timeout=30)
        data = response.json()
        return render_template('iss.html', data=data)
    except Exception as e:
        return f"Error ISS: {str(e)}"

# Endpoint 3: SpaceX Latest Launch
@app.route('/spacex')
def spacex():
    url = "https://api.spacexdata.com/v5/launches/latest"
    try:
        response = requests.get(url, timeout=30)
        data = response.json()
        return render_template('spacex.html', data=data)
    except Exception as e:
        return f"Error SpaceX: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)