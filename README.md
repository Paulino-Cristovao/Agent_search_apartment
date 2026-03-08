# 🏠 ApartmentFinder

> Trouvez votre appartement à louer en Île-de-France — budget maîtrisé.

Modern web application for searching rental apartments in the Paris region (Île-de-France). Built with **FastAPI**, **Jinja2**, and **Tailwind CSS**.

## ✨ Features

- 🔍 **Smart search** — filter by city, budget, rooms, surface, furnished
- 📊 **25 realistic listings** for Paris suburbs (Saint-Denis, Montreuil, Créteil, etc.)
- 🔗 **Deep links** to Leboncoin, SeLoger, Bien'ici, PAP with your criteria
- 📱 **Mobile-first** responsive design
- ⚡ **Fast** — no external API calls, instant results
- 🎨 **Beautiful** — gradient hero, animated cards, modern UI

## 🚀 Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
uvicorn app.main:app --reload --port 8000
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

## 📁 Project Structure

```
app/
├── main.py              # FastAPI routes
├── models.py            # Pydantic data models
├── services/
│   ├── listings.py      # Mock data + deep-link generation
│   └── filters.py       # Search/filter logic
├── static/
│   ├── css/custom.css   # Custom animations & styles
│   └── img/favicon.svg  # App icon
└── templates/
    ├── base.html        # Base layout
    ├── index.html       # Home page
    └── results.html     # Search results
```

## 🔧 Tech Stack

- **Backend**: FastAPI (Python)
- **Templates**: Jinja2
- **Styling**: Tailwind CSS (CDN) + custom CSS
- **Font**: Inter (Google Fonts)

## 📡 API

JSON endpoint available at:

```
GET /api/listings?city=Montreuil&max_price=800&min_rooms=1&sort_by=price
```

## 📝 License

MIT — Demo project for educational purposes.
