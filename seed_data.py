import psycopg2
from pymongo import MongoClient
import random
from datetime import datetime, timedelta
import uuid
import os

IN_DOCKER = os.getenv("IN_DOCKER", "false").lower() == "true"

POSTGRES_CONFIG = {
    "host": "postgres" if IN_DOCKER else "localhost",
    "port": 5432,
    "user": "postgres",
    "password": "postgres123",
    "dbname": "products_db"
}

MONGO_CONFIG = {
    "host": "mongodb" if IN_DOCKER else "localhost",
    "port": 27017,
    "database": "feedback_db"
}

FIRST_NAMES = ["John", "Jane", "Michael", "Sarah", "David", "Emily", "Robert", "Lisa", "James", "Mary",
               "William", "Jennifer", "Richard", "Linda", "Thomas", "Patricia", "Charles", "Elizabeth", "Daniel", "Barbara"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
              "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"]

COMPANY_NAMES = ["TechCorp", "InnovateX", "GlobalGoods", "PrimeWare", "SmartSolutions", "EcoProducts", 
                 "MegaMart", "FutureTech", "QualityFirst", "BestChoice", "ValueMart", "FreshGoods",
                 "ProLine", "TopBrand", "GreenLife", "EcoWay", "SwiftDelivery", "RapidShip"]

CATEGORY_NAMES = ["Electronics", "Clothing", "Food", "Home & Garden", "Sports", "Books", "Toys", 
                  "Health", "Beauty", "Automotive", "Pet Supplies", "Office", "Music", "Movies", "Games"]

PRODUCT_NAMES = {
    "Electronics": ["Smartphone", "Laptop", "Tablet", "Smartwatch", "Headphones", "Camera", "Speaker", "Monitor", "Keyboard", "Mouse"],
    "Clothing": ["T-Shirt", "Jeans", "Dress", "Jacket", "Shoes", "Hat", "Scarf", "Gloves", "Socks", "Belt"],
    "Food": ["Coffee", "Tea", "Snacks", "Cereal", "Pasta", "Rice", "Oil", "Spices", "Honey", "Chocolate"],
    "Home & Garden": ["Lamp", "Chair", "Table", "Vase", "Plant Pot", "Tool Set", "Clock", "Mirror", "Rug", "Cushion"],
    "Sports": ["Ball", "Racket", "Weights", "Yoga Mat", "Bicycle", "Skates", "Swimming Goggles", "Helmet", "Gloves", "Bag"],
    "Books": ["Novel", "Textbook", "Magazine", "Comic", "Dictionary", "Cookbook", "Biography", "Poetry", "Journal", "Guide"],
    "Toys": ["Puzzle", "Doll", "Car", "Robot", "Blocks", "Board Game", "Action Figure", "Plush Toy", "Building Set", "Card Game"],
    "Health": ["Vitamins", "First Aid Kit", "Thermometer", "Blood Pressure Monitor", "Massage Tool", "Air Purifier", "Humidifier", "Scale", "Sleep Aid", "Supplement"],
    "Beauty": ["Moisturizer", "Shampoo", "Soap", "Lipstick", "Perfume", "Nail Polish", "Makeup Kit", "Sunscreen", "Cleanser", "Serum"],
    "Automotive": ["Car Wax", "Floor Mats", "Phone Mount", "Dash Cam", "Seat Covers", "Air Freshener", "Tool Kit", "Jump Starter", "Tire Gauge", "Sunshade"],
    "Pet Supplies": ["Dog Food", "Cat Food", "Pet Toys", "Bed", "Collar", "Leash", "Aquarium", "Bird Feeder", "Litter", "Treats"],
    "Office": ["Notebook", "Pen Set", "Stapler", "Folder", "Calculator", "Desk Lamp", "Chair", "Whiteboard", "Markers", "Paper Clips"],
    "Music": ["Guitar", "Piano", "Drums", "Microphone", "Sheet Music", "Metronome", "Headphones", "Stand", "Cable", "Tuner"],
    "Movies": ["DVD Player", "Projector", "Screen", "Remote", "Cables", "Mount", "Stand", "Speaker", "Subwoofer", "Media Box"],
    "Games": ["Console", "Controller", "Gamepad", "VR Headset", "Racing Wheel", "Arcade Stick", " Steering Wheel", "Light Gun", "Dance Pad", "Memory Card"]
}

CHANGE_TYPES = ["restock", "sale", "return", "adjustment", "damaged"]

SUBJECTS = ["Great product", "Quality issues", "Delivery problem", "Excellent service", "Request for refund",
            "Product defect", "Amazing quality", "Fast shipping", "Love it", "Could be better"]
DESCRIPTIONS = [
    "The product exceeded my expectations. Highly recommended!",
    "Unfortunately, I encountered some issues with the quality.",
    "Delivery was faster than expected. Very satisfied!",
    "The customer service team was very helpful.",
    "I would like to request a refund for this purchase.",
    "There seems to be a defect in the product.",
    "Best purchase I've made this year. Love it!",
    "Shipping was incredibly fast. Impressed!",
    "I'm very happy with this product. Will buy again.",
    "The product is okay but could use some improvements."
]

def create_postgres_tables():
    conn = psycopg2.connect(**POSTGRES_CONFIG)
    cur = conn.cursor()
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            phone VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255),
            phone VARCHAR(50),
            address TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            description TEXT,
            parent_id INTEGER REFERENCES categories(id) ON DELETE SET NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            description TEXT,
            price DECIMAL(10, 2) NOT NULL,
            expiry_date DATE,
            company_id INTEGER REFERENCES companies(id) ON DELETE SET NULL,
            category_id INTEGER REFERENCES categories(id) ON DELETE SET NULL,
            stock INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS inventory_logs (
            id SERIAL PRIMARY KEY,
            product_id INTEGER REFERENCES products(id) ON DELETE CASCADE,
            quantity_change INTEGER NOT NULL,
            change_type VARCHAR(50) NOT NULL,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    cur.close()
    conn.close()
    print("PostgreSQL tables created successfully!")

def populate_postgres():
    conn = psycopg2.connect(**POSTGRES_CONFIG)
    cur = conn.cursor()
    
    print("Populating users...")
    users = []
    for i in range(100):
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        email = f"user{i}@example.com"
        phone = f"+1{random.randint(1000000000, 9999999999)}"
        created_at = datetime.now() - timedelta(days=random.randint(0, 365))
        users.append((name, email, phone, created_at))
    
    cur.executemany(
        "INSERT INTO users (name, email, phone, created_at) VALUES (%s, %s, %s, %s)",
        users
    )
    conn.commit()
    print(f"Inserted {len(users)} users")
    
    print("Populating companies...")
    companies = []
    for i in range(30):
        name = f"{random.choice(COMPANY_NAMES)} Inc."
        email = f"contact{i}@company.com"
        phone = f"+1{random.randint(1000000000, 9999999999)}"
        address = f"{random.randint(1, 999)} Business Street, City {random.randint(1, 100)}"
        created_at = datetime.now() - timedelta(days=random.randint(0, 365))
        companies.append((name, email, phone, address, created_at))
    
    cur.executemany(
        "INSERT INTO companies (name, email, phone, address, created_at) VALUES (%s, %s, %s, %s, %s)",
        companies
    )
    conn.commit()
    print(f"Inserted {len(companies)} companies")
    
    print("Populating categories...")
    categories = []
    for i, cat_name in enumerate(CATEGORY_NAMES):
        description = f"Products in the {cat_name} category"
        parent_id = None if i < 8 else random.randint(1, 8)
        created_at = datetime.now() - timedelta(days=random.randint(0, 365))
        categories.append((cat_name, description, parent_id, created_at))
    
    cur.executemany(
        "INSERT INTO categories (name, description, parent_id, created_at) VALUES (%s, %s, %s, %s)",
        categories
    )
    conn.commit()
    print(f"Inserted {len(categories)} categories")
    
    print("Populating products...")
    products = []
    for i in range(100):
        category_id = random.randint(1, len(CATEGORY_NAMES))
        category_name = CATEGORY_NAMES[category_id - 1]
        product_type = random.choice(PRODUCT_NAMES.get(category_name, ["Product"]))
        name = f"{product_type} {random.choice(['Pro', 'Plus', 'Elite', 'Basic', 'Premium', 'Standard'])} {random.randint(1, 100)}"
        description = f"High quality {product_type.lower()} from our {category_name} collection"
        price = round(random.uniform(5.99, 999.99), 2)
        expiry_date = datetime.now().date() + timedelta(days=random.randint(30, 730)) if random.random() > 0.3 else None
        company_id = random.randint(1, len(companies))
        stock = random.randint(0, 500)
        created_at = datetime.now() - timedelta(days=random.randint(0, 365))
        products.append((name, description, price, expiry_date, company_id, category_id, stock, created_at))
    
    cur.executemany(
        "INSERT INTO products (name, description, price, expiry_date, company_id, category_id, stock, created_at) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
        products
    )
    conn.commit()
    print(f"Inserted {len(products)} products")
    
    print("Populating inventory logs...")
    logs = []
    for i in range(100):
        product_id = random.randint(1, 100)
        quantity_change = random.randint(-50, 100)
        change_type = random.choice(CHANGE_TYPES)
        notes = f"Inventory {change_type} operation"
        created_at = datetime.now() - timedelta(days=random.randint(0, 365))
        logs.append((product_id, quantity_change, change_type, notes, created_at))
    
    cur.executemany(
        "INSERT INTO inventory_logs (product_id, quantity_change, change_type, notes, created_at) VALUES (%s, %s, %s, %s, %s)",
        logs
    )
    conn.commit()
    print(f"Inserted {len(logs)} inventory logs")
    
    cur.close()
    conn.close()
    print("PostgreSQL data population complete!")

def populate_mongodb():
    client = MongoClient(f"mongodb://{MONGO_CONFIG['host']}:{MONGO_CONFIG['port']}")
    db = client[MONGO_CONFIG['database']]
    
    db.ratings.drop()
    db.complaints.drop()
    db.reviews.drop()
    db.support_tickets.drop()
    
    print("Populating ratings...")
    ratings = []
    for i in range(100):
        ratings.append({
            "product_id": random.randint(1, 500),
            "user_id": random.randint(1, 500),
            "stars": random.randint(1, 5),
            "comment": random.choice(SUBJECTS),
            "created_at": datetime.now() - timedelta(days=random.randint(0, 365))
        })
    db.ratings.insert_many(ratings)
    print(f"Inserted {len(ratings)} ratings")
    
    print("Populating complaints...")
    complaints = []
    statuses = ["open", "in-progress", "resolved"]
    for i in range(100):
        complaints.append({
            "product_id": random.randint(1, 500),
            "user_id": random.randint(1, 500),
            "subject": random.choice(SUBJECTS),
            "description": random.choice(DESCRIPTIONS),
            "status": random.choice(statuses),
            "created_at": datetime.now() - timedelta(days=random.randint(0, 365))
        })
    db.complaints.insert_many(complaints)
    print(f"Inserted {len(complaints)} complaints")
    
    print("Populating reviews...")
    reviews = []
    for i in range(100):
        reviews.append({
            "product_id": random.randint(1, 500),
            "user_id": random.randint(1, 500),
            "title": random.choice(SUBJECTS),
            "content": random.choice(DESCRIPTIONS),
            "upvotes": random.randint(0, 200),
            "created_at": datetime.now() - timedelta(days=random.randint(0, 365))
        })
    db.reviews.insert_many(reviews)
    print(f"Inserted {len(reviews)} reviews")
    
    print("Populating support tickets...")
    tickets = []
    statuses = ["open", "in-progress", "resolved", "closed"]
    priorities = ["low", "medium", "high"]
    for i in range(100):
        tickets.append({
            "product_id": random.randint(1, 500),
            "user_id": random.randint(1, 500),
            "subject": random.choice(SUBJECTS),
            "message": random.choice(DESCRIPTIONS),
            "priority": random.choice(priorities),
            "status": random.choice(statuses),
            "created_at": datetime.now() - timedelta(days=random.randint(0, 365))
        })
    db.support_tickets.insert_many(tickets)
    print(f"Inserted {len(tickets)} support tickets")
    
    client.close()
    print("MongoDB data population complete!")

def main():
    print("=" * 50)
    print("Database Seeding Script")
    print("=" * 50)
    
    print("\nStep 1: Creating PostgreSQL tables...")
    create_postgres_tables()
    
    print("\nStep 2: Populating PostgreSQL...")
    populate_postgres()
    
    print("\nStep 3: Populating MongoDB...")
    populate_mongodb()
    
    print("\n" + "=" * 50)
    print("Seeding complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()
