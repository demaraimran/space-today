from flask import Flask, render_template
import requests

app = Flask(__name__)

# Endpoint 1: NASA APOD (Home)
@app.route('/')
def home():
    url = "https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY"
    
    try:
        response = requests.get(url, timeout=30)
        
        # DEBUG: Lihat apa yang NASA kirim
        print("=== NASA RESPONSE ===")
        print(f"Status: {response.status_code}")
        print(f"Text: {response.text[:500]}")  # 500 karakter pertama
        print("====================")
        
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