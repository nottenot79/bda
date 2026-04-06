from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database.postgres import get_db
from models.product import (
    User, UserCreate,
    Company, CompanyCreate,
    Category, CategoryCreate,
    Product, ProductCreate,
    InventoryLog, InventoryLogCreate
)
from database import postgres as pg_db

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("/users", response_model=User)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return pg_db.create_user(db, user)


@router.get("/users", response_model=List[User])
def get_users(db: Session = Depends(get_db)):
    return pg_db.get_users(db)


@router.get("/users/{user_id}", response_model=User)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = pg_db.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    updated = pg_db.update_user(db, user_id, user)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated


@router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    if not pg_db.delete_user(db, user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}


@router.post("/companies", response_model=Company)
def create_company(company: CompanyCreate, db: Session = Depends(get_db)):
    return pg_db.create_company(db, company)


@router.get("/companies", response_model=List[Company])
def get_companies(db: Session = Depends(get_db)):
    return pg_db.get_companies(db)


@router.get("/companies/{company_id}", response_model=Company)
def get_company(company_id: int, db: Session = Depends(get_db)):
    company = pg_db.get_company(db, company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company


@router.put("/companies/{company_id}", response_model=Company)
def update_company(company_id: int, company: CompanyCreate, db: Session = Depends(get_db)):
    updated = pg_db.update_company(db, company_id, company)
    if not updated:
        raise HTTPException(status_code=404, detail="Company not found")
    return updated


@router.delete("/companies/{company_id}")
def delete_company(company_id: int, db: Session = Depends(get_db)):
    if not pg_db.delete_company(db, company_id):
        raise HTTPException(status_code=404, detail="Company not found")
    return {"message": "Company deleted"}


@router.post("/categories", response_model=Category)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return pg_db.create_category(db, category)


@router.get("/categories", response_model=List[Category])
def get_categories(db: Session = Depends(get_db)):
    return pg_db.get_categories(db)


@router.get("/categories/{category_id}", response_model=Category)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = pg_db.get_category(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@router.put("/categories/{category_id}", response_model=Category)
def update_category(category_id: int, category: CategoryCreate, db: Session = Depends(get_db)):
    updated = pg_db.update_category(db, category_id, category)
    if not updated:
        raise HTTPException(status_code=404, detail="Category not found")
    return updated


@router.delete("/categories/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    if not pg_db.delete_category(db, category_id):
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted"}


@router.post("/products", response_model=Product)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return pg_db.create_product(db, product)


@router.get("/products", response_model=List[Product])
def get_products(db: Session = Depends(get_db)):
    return pg_db.get_products(db)


@router.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = pg_db.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, product: ProductCreate, db: Session = Depends(get_db)):
    updated = pg_db.update_product(db, product_id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated


@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    if not pg_db.delete_product(db, product_id):
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted"}


@router.post("/inventory-logs", response_model=InventoryLog)
def create_inventory_log(log: InventoryLogCreate, db: Session = Depends(get_db)):
    result = pg_db.create_inventory_log(db, log)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/inventory-logs", response_model=List[InventoryLog])
def get_inventory_logs(db: Session = Depends(get_db)):
    return pg_db.get_inventory_logs(db)


@router.get("/inventory-logs/{log_id}", response_model=InventoryLog)
def get_inventory_log(log_id: int, db: Session = Depends(get_db)):
    log = pg_db.get_inventory_log(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Inventory log not found")
    return log


@router.delete("/inventory-logs/{log_id}")
def delete_inventory_log(log_id: int, db: Session = Depends(get_db)):
    if not pg_db.delete_inventory_log(db, log_id):
        raise HTTPException(status_code=404, detail="Inventory log not found")
    return {"message": "Inventory log deleted"}
