from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
STATIC_DIR = os.path.join(BASE_DIR, "static")

def init_db():
    db_path = os.path.join(BASE_DIR, "tours.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS searches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_from TEXT,
            country TEXT,
            date_from TEXT,
            nights TEXT,
            tourists TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_search_to_db(city_from: str, country: str, date_from: str, nights: str, tourists: str):
    db_path = os.path.join(BASE_DIR, "tours.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO searches (city_from, country, date_from, nights, tourists)
        VALUES (?, ?, ?, ?, ?)
    """, (city_from, country, date_from, nights, tourists))
    conn.commit()
    conn.close()

init_db()

app = FastAPI(title="Поиск Туров")

# Подключаем статические файлы (CSS)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

templates = Jinja2Templates(directory=TEMPLATES_DIR)

@app.get("/", response_class=HTMLResponse)
async def show_search_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "city_from": "Москва",
            "country": "Испания",
            "date_from": "15 мая",
            "nights": "7-15",
            "tourists": "2 взрослых"
        }
    )

@app.post("/search-tours", response_class=HTMLResponse)
async def handle_tour_search(
    request: Request,
    city_from: str = Form("Москва"),
    country: str = Form("Испания"),
    date_from: str = Form("15 мая"),
    nights: str = Form("7-15"),
    tourists: str = Form("2 взрослых")
):
    save_search_to_db(city_from, country, date_from, nights, tourists)
    return templates.TemplateResponse(
        request=request,
        name="search-tours.html",
        context={
            "city_from": city_from,
            "country": country,
            "date_from": date_from,
            "nights": nights,
            "tourists": tourists
        }
    )

@app.get("/profile", response_class=HTMLResponse)
async def show_profile(request: Request):
    return templates.TemplateResponse(request=request, name="profile.html", context={})

@app.get("/favorites", response_class=HTMLResponse)
async def show_favorites(request: Request):
    return templates.TemplateResponse(request=request, name="favorites.html", context={})

@app.get("/map", response_class=HTMLResponse)
async def show_map(request: Request):
    return templates.TemplateResponse(request=request, name="map.html", context={})

@app.get("/schedule", response_class=HTMLResponse)
async def show_schedule(request: Request):
    return templates.TemplateResponse(request=request, name="schedule.html", context={})

@app.get("/min-prices", response_class=HTMLResponse)
async def show_min_prices(request: Request):
    return templates.TemplateResponse(request=request, name="min-prices.html", context={})

@app.get("/hot-tours", response_class=HTMLResponse)
async def show_hot_tours(request: Request):
    return templates.TemplateResponse(request=request, name="hot-tours.html", context={})

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)