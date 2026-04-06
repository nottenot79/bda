# Product Rating System

A full-stack application that connects to two databases (PostgreSQL and MongoDB) with a FastAPI backend and Streamlit UI, featuring threading for parallel data fetching.

## Architecture

```
product-rating-system/
├── config.yaml                 # Configuration file
├── docker-compose.yml          # Docker services
├── backend/                    # FastAPI backend
│   ├── main.py                 # FastAPI app entry point
│   ├── config.py              # Config loader
│   ├── models/               # Pydantic models
│   ├── database/             # Database connections
│   └── routers/              # API endpoints
├── streamlit/                 # Streamlit UI
│   ├── app.py                # Main app
│   └── pages/                # UI pages
└── README.md
```

## Databases

### PostgreSQL (Products)
- **users** - User accounts
- **companies** - Company information
- **categories** - Product categories (hierarchical)
- **products** - Product catalog
- **inventory_logs** - Stock change tracking

### MongoDB (Feedback)
- **ratings** - Product ratings (1-5 stars)
- **complaints** - Customer complaints
- **reviews** - Product reviews with upvotes
- **support_tickets** - Support requests

## Features

- Full CRUD operations for all tables/collections
- Threading for parallel database queries
- Three UI interfaces:
  1. **Products UI** - Manage PostgreSQL data
  2. **Feedback UI** - Manage MongoDB data
  3. **Dashboard** - Unified view with aggregated data

## Quick Start

### Using Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Services
- **PostgreSQL**: localhost:5432
- **MongoDB**: localhost:27017
- **FastAPI**: http://localhost:8000
- **Streamlit**: http://localhost:8501

### Manual Setup

**Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

**Frontend:**
```bash
cd streamlit
pip install -r requirements.txt
streamlit run app.py
```

## API Endpoints

### Products (PostgreSQL)
- `GET/POST /products/users`
- `GET/PUT/DELETE /products/users/{id}`
- `GET/POST /products/companies`
- `GET/PUT/DELETE /products/companies/{id}`
- `GET/POST /products/categories`
- `GET/PUT/DELETE /products/categories/{id}`
- `GET/POST /products/products`
- `GET/PUT/DELETE /products/products/{id}`
- `GET/POST /products/inventory-logs`
- `DELETE /products/inventory-logs/{id}`

### Feedback (MongoDB)
- `GET/POST /feedback/ratings`
- `GET/PUT/DELETE /feedback/ratings/{id}`
- `GET/POST /feedback/complaints`
- `GET/PUT/DELETE /feedback/complaints/{id}`
- `GET/POST /feedback/reviews`
- `GET/PUT/DELETE /feedback/reviews/{id}`
- `GET/POST /feedback/support-tickets`
- `GET/PUT/DELETE /feedback/support-tickets/{id}`

### Dashboard
- `GET /dashboard/all` - Fetch all data (threaded)
- `GET /dashboard/products-with-feedback` - Products with aggregated feedback
- `GET /dashboard/summary` - Summary statistics

## Configuration

Edit `config.yaml` to customize:
- Database connection details
- Server ports
- Thread pool size
