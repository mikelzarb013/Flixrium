# FLIXRIUM — All your entertainment. One place.

A premium, cinematic entertainment platform built from scratch with Apple-inspired design principles. FLIXRIUM combines the best features from media libraries like Jellyfin and download managers like Mediarium into one cohesive, independent application — without connecting to or depending on either.

## 🎯 Overview

FLIXRIUM brings together:

| Feature | Description |
|---------|-------------|
| **Home** | Cinematic home screen with hero content, Continue Watching, Recently Added, and Collections |
| **Movies** | Browse and explore movies with genre filtering |
| **TV Shows** | Browse TV shows with seasons and episodes |
| **Discover** | Trending movies and popular TV shows |
| **Global Search** | Search across movies, TV shows, and collections |
| **Downloads** | Download management with progress tracking and queue |
| **Activity** | Viewing history, notifications, and user activity feed |
| **Watchlist** | Save movies and TV shows to watch later |
| **Settings** | User preferences, playback options, notifications, downloads |
| **User Profiles** | Multi-profile support with personalized settings |

## 🍎 Design

FLIXRIUM uses the **Apple Design Skill** as its primary design authority, applying:

- Beautiful typography (SF Pro Display, SF Pro Text)
- Consistent spacing and alignment
- Elegant restrained colour palette (midnight navy, electric-blue accents)
- Premium frosted-glass elements (backdrop blur, translucency)
- Refined buttons, cards, and navigation
- Smooth, purposeful animations
- Excellent accessibility and contrast
- Responsive desktop, tablet, and mobile interfaces

**Visual identity:** Midnight navy surfaces, electric-blue accents, premium frosted-glass elements, large cinematic artwork, elegant rounded cards, subtle lighting and depth, minimal clean navigation.

## 🏗️ Architecture

```
FLIXRIUM/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── api/v1/         # REST API routes
│   │   ├── core/           # Config, security, dependencies
│   │   ├── db/             # Database connection & initialization
│   │   ├── models/         # SQLAlchemy models
│   │   └── schemas/        # Pydantic schemas
│   ├── data/               # SQLite database file
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env.example
├── frontend/               # React + TypeScript + Vite frontend
│   ├── src/
│   │   ├── components/     # Reusable UI components
│   │   ├── context/        # React context (Auth)
│   │   ├── pages/          # Application pages
│   │   ├── services/       # API service layer
│   │   └── types/          # TypeScript type definitions
│   ├── Dockerfile
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.ts
├── tests/                  # Automated tests
├── docker-compose.yml      # Multi-container deployment
└── README.md
```

### Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python 3.13, FastAPI, SQLAlchemy 2.0, aiosqlite |
| Database | SQLite (development), PostgreSQL compatible |
| Authentication | JWT (python-jose), bcrypt password hashing |
| Frontend | React 18, TypeScript, Tailwind CSS, Vite |
| Icons | Lucide React |
| Container | Docker, Docker Compose |

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Docker & Docker Compose (for containerized deployment)

### Option 1: Docker Compose (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd FLIXRIUM

# Copy environment variables
cp backend/.env.example backend/.env
# Edit backend/.env and set SECRET_KEY to a secure value

# Start all services
docker-compose up -d

# Access the application
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Option 2: Manual Installation

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env
# Edit .env and set SECRET_KEY

# Initialize database with demo data
python -c "import asyncio; from app.db.init_db import init_db; asyncio.run(init_db())"

# Start the server
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev

# Access at http://localhost:5173
```

### Demo Credentials

| Username | Password |
|----------|----------|
| demo | demo1234 |

Demo data is clearly labeled in the application. Create your own account via the Register page.

## 📦 API Endpoints

### Authentication
- `POST /api/v1/auth/login` — User login
- `POST /api/v1/auth/register` — User registration
- `GET /api/v1/auth/me` — Get current user

### Media
- `GET /api/v1/media/movies` — List movies
- `GET /api/v1/media/movies/{id}` — Get movie details
- `GET /api/v1/media/tv-shows` — List TV shows
- `GET /api/v1/media/tv-shows/{id}` — Get TV show details
- `GET /api/v1/media/genres` — List genres
- `GET /api/v1/media/collections` — List collections
- `GET /api/v1/media/search?q=query` — Search media

### Downloads
- `GET /api/v1/downloads/downloads` — List downloads
- `POST /api/v1/downloads/downloads` — Create download

### Activity
- `GET /api/v1/activity/activity` — Get activity feed

### Watchlist
- `GET /api/v1/watchlist/watchlist` — Get watchlist items
- `POST /api/v1/watchlist/watchlist` — Add to watchlist

### Settings
- `GET /api/v1/settings/settings` — Get user settings
- `PUT /api/v1/settings/settings` — Update user settings

Interactive API documentation is available at `http://localhost:8000/docs` when the backend is running.

## 🧪 Testing

### Backend Tests

```bash
cd backend
python -m pytest ../tests/ -v
```

### Frontend Build

```bash
cd frontend
npm run build
npm run preview  # Preview production build
```

## 🔐 Security

- Passwords are hashed with bcrypt
- JWT tokens for stateless authentication
- CORS configured for frontend origins
- No secrets committed to version control
- `.env.example` provided for configuration

**Never commit `.env` files or production secrets.**

## 📱 Responsive Design

FLIXRIUM is fully responsive:

| Breakpoint | Layout |
|------------|--------|
| Mobile (< 768px) | Bottom tab navigation, single column |
| Tablet (768px–1024px) | Hybrid layout |
| Desktop (> 1024px) | Persistent sidebar, multi-column grids |

## 🙏 Acknowledgments

FLIXRIUM was inspired by:

- **Jellyfin** — Media library organization, playback, user profiles
- **Mediarium** — Download management, discovery experience
- **Apple Design Skill** — Design system authority (https://github.com/dickwu/apple-design-skill)

**Important:** FLIXRIUM is a standalone application. It does not connect to Jellyfin or Mediarium, does not use their APIs, and does not require either to be installed.

## 📄 License

This project is proprietary and created for demonstration purposes. All demo data is clearly labeled and is not real media content.

---

**FLIXRIUM** — All your entertainment. One place.
