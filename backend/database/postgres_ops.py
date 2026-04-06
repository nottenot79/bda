from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime
from models.product import (
    User, UserCreate,
    Company, CompanyCreate,
    Category, CategoryCreate,
    Product, ProductCreate,
    InventoryLog, InventoryLogCreate
)


def create_user(db: Session, user: UserCreate) -> User:
    result = db.execute(
        text("INSERT INTO users (name, email, phone) VALUES (:name, :email, :phone) RETURNING *"),
        {"name": user.name, "email": user.email, "phone": user.phone}
    )
    db.commit()
    row = result.fetchone()
    return User(
        id=row.id, name=row.name, email=row.email,
        phone=row.phone, created_at=row.created_at
    )


def get_users(db: Session):
    results = db.execute(text("SELECT * FROM users ORDER BY created_at DESC")).fetchall()
    return [
        User(id=r.id, name=r.name, email=r.email, phone=r.phone, created_at=r.created_at)
        for r in results
    ]


def get_user(db: Session, user_id: int):
    result = db.execute(text("SELECT * FROM users WHERE id = :id"), {"id": user_id}).fetchone()
    if not result:
        return None
    return User(id=result.id, name=result.name, email=result.email, phone=result.phone, created_at=result.created_at)


def update_user(db: Session, user_id: int, user: UserCreate):
    db.execute(
        text("UPDATE users SET name = :name, email = :email, phone = :phone WHERE id = :id"),
        {"name": user.name, "email": user.email, "phone": user.phone, "id": user_id}
    )
    db.commit()
    return get_user(db, user_id)


def delete_user(db: Session, user_id: int):
    db.execute(text("DELETE FROM users WHERE id = :id"), {"id": user_id})
    db.commit()
    return True


def create_company(db: Session, company: CompanyCreate) -> Company:
    result = db.execute(
        text("INSERT INTO companies (name, email, phone, address) VALUES (:name, :email, :phone, :address) RETURNING *"),
        {"name": company.name, "email": company.email, "phone": company.phone, "address": company.address}
    )
    db.commit()
    row = result.fetchone()
    return Company(
        id=row.id, name=row.name, email=row.email,
        phone=row.phone, address=row.address, created_at=row.created_at
    )


def get_companies(db: Session):
    results = db.execute(text("SELECT * FROM companies ORDER BY created_at DESC")).fetchall()
    return [
        Company(id=r.id, name=r.name, email=r.email, phone=r.phone, address=r.address, created_at=r.created_at)
        for r in results
    ]


def get_company(db: Session, company_id: int):
    result = db.execute(text("SELECT * FROM companies WHERE id = :id"), {"id": company_id}).fetchone()
    if not result:
        return None
    return Company(id=result.id, name=result.name, email=result.email, phone=result.phone, address=result.address, created_at=result.created_at)


def update_company(db: Session, company_id: int, company: CompanyCreate):
    db.execute(
        text("UPDATE companies SET name = :name, email = :email, phone = :phone, address = :address WHERE id = :id"),
        {"name": company.name, "email": company.email, "phone": company.phone, "address": company.address, "id": company_id}
    )
    db.commit()
    return get_company(db, company_id)


def delete_company(db: Session, company_id: int):
    db.execute(text("DELETE FROM companies WHERE id = :id"), {"id": company_id})
    db.commit()
    return True


def create_category(db: Session, category: CategoryCreate) -> Category:
    result = db.execute(
        text("INSERT INTO categories (name, description, parent_id) VALUES (:name, :description, :parent_id) RETURNING *"),
        {"name": category.name, "description": category.description, "parent_id": category.parent_id}
    )
    db.commit()
    row = result.fetchone()
    return Category(
        id=row.id, name=row.name, description=row.description,
        parent_id=row.parent_id, created_at=row.created_at
    )


def get_categories(db: Session):
    results = db.execute(text("SELECT * FROM categories ORDER BY created_at DESC")).fetchall()
    return [
        Category(id=r.id, name=r.name, description=r.description, parent_id=r.parent_id, created_at=r.created_at)
        for r in results
    ]


def get_category(db: Session, category_id: int):
    result = db.execute(text("SELECT * FROM categories WHERE id = :id"), {"id": category_id}).fetchone()
    if not result:
        return None
    return Category(id=result.id, name=result.name, description=result.description, parent_id=result.parent_id, created_at=result.created_at)


def update_category(db: Session, category_id: int, category: CategoryCreate):
    db.execute(
        text("UPDATE categories SET name = :name, description = :description, parent_id = :parent_id WHERE id = :id"),
        {"name": category.name, "description": category.description, "parent_id": category.parent_id, "id": category_id}
    )
    db.commit()
    return get_category(db, category_id)


def delete_category(db: Session, category_id: int):
    db.execute(text("DELETE FROM categories WHERE id = :id"), {"id": category_id})
    db.commit()
    return True


def create_product(db: Session, product: ProductCreate) -> Product:
    result = db.execute(
        text("""INSERT INTO products (name, description, price, expiry_date, company_id, category_id, stock)
           VALUES (:name, :description, :price, :expiry_date, :company_id, :category_id, :stock) RETURNING *"""),
        {
            "name": product.name, "description": product.description, "price": product.price,
            "expiry_date": product.expiry_date, "company_id": product.company_id,
            "category_id": product.category_id, "stock": product.stock
        }
    )
    db.commit()
    row = result.fetchone()
    return Product(
        id=row.id, name=row.name, description=row.description, price=row.price,
        expiry_date=row.expiry_date, company_id=row.company_id, category_id=row.category_id,
        stock=row.stock, created_at=row.created_at
    )


def get_products(db: Session):
    results = db.execute(text("SELECT * FROM products ORDER BY created_at DESC")).fetchall()
    return [
        Product(
            id=r.id, name=r.name, description=r.description, price=r.price,
            expiry_date=r.expiry_date, company_id=r.company_id, category_id=r.category_id,
            stock=r.stock, created_at=r.created_at
        )
        for r in results
    ]


def get_product(db: Session, product_id: int):
    result = db.execute(text("SELECT * FROM products WHERE id = :id"), {"id": product_id}).fetchone()
    if not result:
        return None
    return Product(
        id=result.id, name=result.name, description=result.description, price=result.price,
        expiry_date=result.expiry_date, company_id=result.company_id, category_id=result.category_id,
        stock=result.stock, created_at=result.created_at
    )


def update_product(db: Session, product_id: int, product: ProductCreate):
    db.execute(
        text("""UPDATE products SET name = :name, description = :description, price = :price,
           expiry_date = :expiry_date, company_id = :company_id, category_id = :category_id, stock = :stock
           WHERE id = :id"""),
        {
            "name": product.name, "description": product.description, "price": product.price,
            "expiry_date": product.expiry_date, "company_id": product.company_id,
            "category_id": product.category_id, "stock": product.stock, "id": product_id
        }
    )
    db.commit()
    return get_product(db, product_id)


def delete_product(db: Session, product_id: int):
    db.execute(text("DELETE FROM products WHERE id = :id"), {"id": product_id})
    db.commit()
    return True


def create_inventory_log(db: Session, log: InventoryLogCreate):
    product = get_product(db, log.product_id)
    if not product:
        return {"error": "Product not found"}
    
    new_stock = product.stock + log.quantity_change
    if new_stock < 0:
        return {"error": "Insufficient stock"}
    
    result = db.execute(
        text("INSERT INTO inventory_logs (product_id, quantity_change, change_type, notes) VALUES (:product_id, :quantity_change, :change_type, :notes) RETURNING *"),
        {"product_id": log.product_id, "quantity_change": log.quantity_change, "change_type": log.change_type, "notes": log.notes}
    )
    db.execute(
        text("UPDATE products SET stock = :stock WHERE id = :id"),
        {"stock": new_stock, "id": log.product_id}
    )
    db.commit()
    
    row = result.fetchone()
    return InventoryLog(
        id=row.id, product_id=row.product_id, quantity_change=row.quantity_change,
        change_type=row.change_type, notes=row.notes, created_at=row.created_at
    )


def get_inventory_logs(db: Session):
    results = db.execute(text("SELECT * FROM inventory_logs ORDER BY created_at DESC")).fetchall()
    return [
        InventoryLog(
            id=r.id, product_id=r.product_id, quantity_change=r.quantity_change,
            change_type=r.change_type, notes=r.notes, created_at=r.created_at
        )
        for r in results
    ]


def get_inventory_log(db: Session, log_id: int):
    result = db.execute(text("SELECT * FROM inventory_logs WHERE id = :id"), {"id": log_id}).fetchone()
    if not result:
        return None
    return InventoryLog(
        id=result.id, product_id=result.product_id, quantity_change=result.quantity_change,
        change_type=result.change_type, notes=result.notes, created_at=result.created_at
    )


def delete_inventory_log(db: Session, log_id: int):
    db.execute(text("DELETE FROM inventory_logs WHERE id = :id"), {"id": log_id})
    db.commit()
    return True
