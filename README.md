# 🚀 Space Today

Aplikasi web sederhana yang mengintegrasikan 3 Public API:
- NASA APOD (Astronomy Picture of the Day)
- Where The ISS At (Real-time ISS tracking)
- SpaceX API (Latest launch data)

## 🛠️ Tech Stack
- Python Flask
- HTML/CSS
- Requests library

## 📡 API Endpoints
| Endpoint | URL | Description |
|----------|-----|-------------|
| Home | `/` | NASA APOD daily image |
| ISS | `/iss` | Real-time ISS position |
| SpaceX | `/spacex` | Latest SpaceX launch |

## 🚀 How to Run
```bash
cd space-today
venv\Scripts\activate
python app.py

## 🔗 API Sources
| API | URL | Dokumentasi |
|-----|-----|-------------|
| NASA APOD | https://api.nasa.gov/planetary/apod | https://api.nasa.gov |
| Where The ISS At | https://api.wheretheiss.at/v1/satellites/25544 | https://wheretheiss.at |
| SpaceX | https://api.spacexdata.com/v5/launches/latest | https://github.com/r-spacex/SpaceX-API |