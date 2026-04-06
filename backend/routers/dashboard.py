from fastapi import APIRouter
from concurrent.futures import ThreadPoolExecutor
from typing import List, Dict, Any
from config import config
from database import postgres as pg_db, mongodb
from database.postgres import SessionLocal

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])
executor = ThreadPoolExecutor(max_workers=config.threading.max_workers)


def fetch_products() -> List[Dict[str, Any]]:
    db = SessionLocal()
    try:
        products = pg_db.get_products(db)
        return [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "price": float(p.price),
                "expiry_date": str(p.expiry_date) if p.expiry_date else None,
                "company_id": p.company_id,
                "category_id": p.category_id,
                "stock": p.stock,
                "created_at": str(p.created_at)
            }
            for p in products
        ]
    finally:
        db.close()


def fetch_users() -> List[Dict[str, Any]]:
    db = SessionLocal()
    try:
        users = pg_db.get_users(db)
        return [
            {
                "id": u.id,
                "name": u.name,
                "email": u.email,
                "phone": u.phone,
                "created_at": str(u.created_at)
            }
            for u in users
        ]
    finally:
        db.close()


def fetch_companies() -> List[Dict[str, Any]]:
    db = SessionLocal()
    try:
        companies = pg_db.get_companies(db)
        return [
            {
                "id": c.id,
                "name": c.name,
                "email": c.email,
                "phone": c.phone,
                "address": c.address,
                "created_at": str(c.created_at)
            }
            for c in companies
        ]
    finally:
        db.close()


def fetch_categories() -> List[Dict[str, Any]]:
    db = SessionLocal()
    try:
        categories = pg_db.get_categories(db)
        return [
            {
                "id": c.id,
                "name": c.name,
                "description": c.description,
                "parent_id": c.parent_id,
                "created_at": str(c.created_at)
            }
            for c in categories
        ]
    finally:
        db.close()


def fetch_inventory_logs() -> List[Dict[str, Any]]:
    db = SessionLocal()
    try:
        logs = pg_db.get_inventory_logs(db)
        return [
            {
                "id": l.id,
                "product_id": l.product_id,
                "quantity_change": l.quantity_change,
                "change_type": l.change_type,
                "notes": l.notes,
                "created_at": str(l.created_at)
            }
            for l in logs
        ]
    finally:
        db.close()


def fetch_ratings() -> List[Dict[str, Any]]:
    ratings = mongodb.get_ratings()
    return [
        {
            "id": r.id,
            "product_id": r.product_id,
            "user_id": r.user_id,
            "stars": r.stars,
            "comment": r.comment,
            "created_at": str(r.created_at)
        }
        for r in ratings
    ]


def fetch_complaints() -> List[Dict[str, Any]]:
    complaints = mongodb.get_complaints()
    return [
        {
            "id": c.id,
            "product_id": c.product_id,
            "user_id": c.user_id,
            "subject": c.subject,
            "description": c.description,
            "status": c.status,
            "created_at": str(c.created_at)
        }
        for c in complaints
    ]


def fetch_reviews() -> List[Dict[str, Any]]:
    reviews = mongodb.get_reviews()
    return [
        {
            "id": r.id,
            "product_id": r.product_id,
            "user_id": r.user_id,
            "title": r.title,
            "content": r.content,
            "upvotes": r.upvotes,
            "created_at": str(r.created_at)
        }
        for r in reviews
    ]


def fetch_tickets() -> List[Dict[str, Any]]:
    tickets = mongodb.get_tickets()
    return [
        {
            "id": t.id,
            "product_id": t.product_id,
            "user_id": t.user_id,
            "subject": t.subject,
            "message": t.message,
            "priority": t.priority,
            "status": t.status,
            "created_at": str(t.created_at)
        }
        for t in tickets
    ]


@router.get("/all")
def get_all_data():
    products_future = executor.submit(fetch_products)
    users_future = executor.submit(fetch_users)
    companies_future = executor.submit(fetch_companies)
    categories_future = executor.submit(fetch_categories)
    inventory_future = executor.submit(fetch_inventory_logs)
    ratings_future = executor.submit(fetch_ratings)
    complaints_future = executor.submit(fetch_complaints)
    reviews_future = executor.submit(fetch_reviews)
    tickets_future = executor.submit(fetch_tickets)

    products = products_future.result()
    users = users_future.result()
    companies = companies_future.result()
    categories = categories_future.result()
    inventory = inventory_future.result()
    ratings = ratings_future.result()
    complaints = complaints_future.result()
    reviews = reviews_future.result()
    tickets = tickets_future.result()

    return {
        "products": products,
        "users": users,
        "companies": companies,
        "categories": categories,
        "inventory_logs": inventory,
        "ratings": ratings,
        "complaints": complaints,
        "reviews": reviews,
        "support_tickets": tickets
    }


@router.get("/products-with-feedback")
def get_products_with_feedback():
    products_future = executor.submit(fetch_products)
    ratings_future = executor.submit(fetch_ratings)
    reviews_future = executor.submit(fetch_reviews)
    complaints_future = executor.submit(fetch_complaints)

    products = products_future.result()
    ratings = ratings_future.result()
    reviews = reviews_future.result()
    complaints = complaints_future.result()

    product_ids = {p["id"] for p in products}
    
    product_stats = {}
    for p_id in product_ids:
        product_ratings = [r for r in ratings if r["product_id"] == p_id]
        avg_rating = sum(r["stars"] for r in product_ratings) / len(product_ratings) if product_ratings else 0
        product_reviews = [r for r in reviews if r["product_id"] == p_id]
        product_complaints = [c for c in complaints if c["product_id"] == p_id]
        open_complaints = len([c for c in product_complaints if c["status"] == "open"])

        product_stats[p_id] = {
            "avg_rating": round(avg_rating, 2),
            "review_count": len(product_reviews),
            "total_upvotes": sum(r["upvotes"] for r in product_reviews),
            "open_complaints": open_complaints
        }

    enriched_products = []
    for p in products:
        stats = product_stats.get(p["id"], {
            "avg_rating": 0,
            "review_count": 0,
            "total_upvotes": 0,
            "open_complaints": 0
        })
        enriched_products.append({**p, **stats})

    return {"products": enriched_products}


@router.get("/summary")
def get_summary():
    ratings_future = executor.submit(fetch_ratings)
    complaints_future = executor.submit(fetch_complaints)
    reviews_future = executor.submit(fetch_reviews)
    tickets_future = executor.submit(fetch_tickets)
    users_future = executor.submit(fetch_users)
    products_future = executor.submit(fetch_products)

    ratings = ratings_future.result()
    complaints = complaints_future.result()
    reviews = reviews_future.result()
    tickets = tickets_future.result()
    users = users_future.result()
    products = products_future.result()

    total_ratings = len(ratings)
    avg_rating = sum(r["stars"] for r in ratings) / total_ratings if total_ratings else 0
    
    open_complaints = len([c for c in complaints if c["status"] == "open"])
    in_progress_complaints = len([c for c in complaints if c["status"] == "in-progress"])
    resolved_complaints = len([c for c in complaints if c["status"] == "resolved"])

    open_tickets = len([t for t in tickets if t["status"] == "open"])
    high_priority_tickets = len([t for t in tickets if t["priority"] == "high"])

    return {
        "products_count": len(products),
        "users_count": len(users),
        "total_ratings": total_ratings,
        "average_rating": round(avg_rating, 2),
        "total_reviews": len(reviews),
        "total_upvotes": sum(r["upvotes"] for r in reviews),
        "total_complaints": len(complaints),
        "open_complaints": open_complaints,
        "in_progress_complaints": in_progress_complaints,
        "resolved_complaints": resolved_complaints,
        "total_tickets": len(tickets),
        "open_tickets": open_tickets,
        "high_priority_tickets": high_priority_tickets
    }
