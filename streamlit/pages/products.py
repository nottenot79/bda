import streamlit as st
import requests
import pandas as pd
from datetime import date

import os
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

st.set_page_config(page_title="Products Management", layout="wide")

st.title("Products Management")
st.markdown("Full CRUD for Products Database (PostgreSQL)")

tabs = st.tabs(["Users", "Companies", "Categories", "Products", "Inventory Logs"])

def make_request(method, endpoint, data=None):
    url = f"{API_BASE_URL}{endpoint}"
    try:
        if method == "GET":
            return requests.get(url, timeout=10)
        elif method == "POST":
            return requests.post(url, json=data, timeout=10)
        elif method == "PUT":
            return requests.put(url, json=data, timeout=10)
        elif method == "DELETE":
            return requests.delete(url, timeout=10)
    except Exception as e:
        return None

with tabs[0]:
    st.header("Users CRUD")
    
    with st.expander("Add New User"):
        with st.form("add_user"):
            name = st.text_input("Name *", placeholder="Enter user name")
            email = st.text_input("Email *", placeholder="user@example.com")
            phone = st.text_input("Phone", placeholder="+1234567890")
            if st.form_submit_button("Create User"):
                if name and email:
                    response = make_request("POST", "/products/users", {"name": name, "email": email, "phone": phone})
                    if response and response.status_code == 200:
                        st.success("User created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create user")
                else:
                    st.warning("Name and email are required")
    
    st.subheader("All Users")
    if st.button("Refresh Users"):
        st.rerun()
    
    response = make_request("GET", "/products/users")
    if response and response.status_code == 200:
        users = response.json()
        if users:
            df = pd.DataFrame(users)
            st.dataframe(df, use_container_width=True)
            
            st.subheader("Update / Delete User")
            user_ids = [u["id"] for u in users]
            selected_id = st.selectbox("Select User ID", user_ids)
            
            if selected_id:
                user = next((u for u in users if u["id"] == selected_id), None)
                if user:
                    with st.expander("Edit User"):
                        with st.form("update_user"):
                            new_name = st.text_input("Name", value=user["name"])
                            new_email = st.text_input("Email", value=user["email"])
                            new_phone = st.text_input("Phone", value=user["phone"] or "")
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update User"):
                                    resp = make_request("PUT", f"/products/users/{selected_id}", {"name": new_name, "email": new_email, "phone": new_phone})
                                    if resp and resp.status_code == 200:
                                        st.success("User updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete User", type="secondary"):
                                    resp = make_request("DELETE", f"/products/users/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("User deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No users found")
    else:
        st.error("Failed to fetch users")

with tabs[1]:
    st.header("Companies CRUD")
    
    with st.expander("Add New Company"):
        with st.form("add_company"):
            name = st.text_input("Company Name *", placeholder="Enter company name")
            email = st.text_input("Email", placeholder="company@example.com")
            phone = st.text_input("Phone", placeholder="+1234567890")
            address = st.text_area("Address", placeholder="Enter company address")
            if st.form_submit_button("Create Company"):
                if name:
                    response = make_request("POST", "/products/companies", {"name": name, "email": email, "phone": phone, "address": address})
                    if response and response.status_code == 200:
                        st.success("Company created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create company")
                else:
                    st.warning("Company name is required")
    
    st.subheader("All Companies")
    if st.button("Refresh Companies"):
        st.rerun()
    
    response = make_request("GET", "/products/companies")
    if response and response.status_code == 200:
        companies = response.json()
        if companies:
            df = pd.DataFrame(companies)
            st.dataframe(df, use_container_width=True)
            
            st.subheader("Update / Delete Company")
            company_ids = [c["id"] for c in companies]
            selected_id = st.selectbox("Select Company ID", company_ids, key="company_select")
            
            if selected_id:
                company = next((c for c in companies if c["id"] == selected_id), None)
                if company:
                    with st.expander("Edit Company"):
                        with st.form("update_company"):
                            new_name = st.text_input("Company Name", value=company["name"])
                            new_email = st.text_input("Email", value=company["email"] or "")
                            new_phone = st.text_input("Phone", value=company["phone"] or "")
                            new_address = st.text_area("Address", value=company["address"] or "")
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Company"):
                                    resp = make_request("PUT", f"/products/companies/{selected_id}", {"name": new_name, "email": new_email, "phone": new_phone, "address": new_address})
                                    if resp and resp.status_code == 200:
                                        st.success("Company updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete Company", type="secondary"):
                                    resp = make_request("DELETE", f"/products/companies/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("Company deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No companies found")
    else:
        st.error("Failed to fetch companies")

with tabs[2]:
    st.header("Categories CRUD")
    
    response_companies = make_request("GET", "/products/categories")
    categories_list = response_companies.json() if response_companies and response_companies.status_code == 200 else []
    
    with st.expander("Add New Category"):
        with st.form("add_category"):
            name = st.text_input("Category Name *", placeholder="Enter category name")
            description = st.text_area("Description", placeholder="Enter description")
            parent_id = st.number_input("Parent Category ID (optional)", min_value=0, value=0, step=1)
            if st.form_submit_button("Create Category"):
                if name:
                    data = {"name": name, "description": description}
                    if parent_id > 0:
                        data["parent_id"] = parent_id
                    response = make_request("POST", "/products/categories", data)
                    if response and response.status_code == 200:
                        st.success("Category created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create category")
                else:
                    st.warning("Category name is required")
    
    st.subheader("All Categories")
    if st.button("Refresh Categories"):
        st.rerun()
    
    response = make_request("GET", "/products/categories")
    if response and response.status_code == 200:
        categories = response.json()
        if categories:
            df = pd.DataFrame(categories)
            st.dataframe(df, use_container_width=True)
            
            st.subheader("Update / Delete Category")
            category_ids = [c["id"] for c in categories]
            selected_id = st.selectbox("Select Category ID", category_ids, key="category_select")
            
            if selected_id:
                category = next((c for c in categories if c["id"] == selected_id), None)
                if category:
                    with st.expander("Edit Category"):
                        with st.form("update_category"):
                            new_name = st.text_input("Category Name", value=category["name"])
                            new_description = st.text_area("Description", value=category["description"] or "")
                            new_parent_id = st.number_input("Parent Category ID", min_value=0, value=category["parent_id"] or 0, step=1)
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Category"):
                                    data = {"name": new_name, "description": new_description}
                                    if new_parent_id > 0:
                                        data["parent_id"] = new_parent_id
                                    resp = make_request("PUT", f"/products/categories/{selected_id}", data)
                                    if resp and resp.status_code == 200:
                                        st.success("Category updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete Category", type="secondary"):
                                    resp = make_request("DELETE", f"/products/categories/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("Category deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No categories found")
    else:
        st.error("Failed to fetch categories")

with tabs[3]:
    st.header("Products CRUD")
    
    response_companies = make_request("GET", "/products/companies")
    response_categories = make_request("GET", "/products/categories")
    companies = response_companies.json() if response_companies and response_companies.status_code == 200 else []
    categories = response_categories.json() if response_categories and response_categories.status_code == 200 else []
    
    with st.expander("Add New Product"):
        with st.form("add_product"):
            name = st.text_input("Product Name *", placeholder="Enter product name")
            description = st.text_area("Description", placeholder="Enter description")
            price = st.number_input("Price *", min_value=0.0, step=0.01, format="%.2f")
            expiry_date = st.date_input("Expiry Date", value=None)
            company_id = st.selectbox("Company", [0] + [c["id"] for c in companies], format_func=lambda x: "Select Company" if x == 0 else next((c["name"] for c in companies if c["id"] == x), str(x)))
            category_id = st.selectbox("Category", [0] + [c["id"] for c in categories], format_func=lambda x: "Select Category" if x == 0 else next((c["name"] for c in categories if c["id"] == x), str(x)))
            stock = st.number_input("Stock", min_value=0, value=0, step=1)
            
            if st.form_submit_button("Create Product"):
                if name and price > 0:
                    data = {"name": name, "description": description, "price": price, "stock": stock}
                    if expiry_date:
                        data["expiry_date"] = str(expiry_date)
                    if company_id > 0:
                        data["company_id"] = company_id
                    if category_id > 0:
                        data["category_id"] = category_id
                    response = make_request("POST", "/products/products", data)
                    if response and response.status_code == 200:
                        st.success("Product created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create product")
                else:
                    st.warning("Name and valid price are required")
    
    st.subheader("All Products")
    if st.button("Refresh Products"):
        st.rerun()
    
    response = make_request("GET", "/products/products")
    if response and response.status_code == 200:
        products = response.json()
        if products:
            df = pd.DataFrame(products)
            st.dataframe(df, use_container_width=True)
            
            st.subheader("Update / Delete Product")
            product_ids = [p["id"] for p in products]
            selected_id = st.selectbox("Select Product ID", product_ids, key="product_select")
            
            if selected_id:
                product = next((p for p in products if p["id"] == selected_id), None)
                if product:
                    with st.expander("Edit Product"):
                        with st.form("update_product"):
                            new_name = st.text_input("Product Name", value=product["name"])
                            new_description = st.text_area("Description", value=product["description"] or "")
                            new_price = st.number_input("Price", min_value=0.0, value=float(product["price"]), step=0.01, format="%.2f")
                            new_expiry = st.date_input("Expiry Date", value=date.fromisoformat(product["expiry_date"]) if product["expiry_date"] else None)
                            new_company = st.selectbox("Company", [0] + [c["id"] for c in companies], index=([0] + [c["id"] for c in companies]).index(product["company_id"]) if product["company_id"] in [c["id"] for c in companies] else 0, format_func=lambda x: "Select Company" if x == 0 else next((c["name"] for c in companies if c["id"] == x), str(x)))
                            new_category = st.selectbox("Category", [0] + [c["id"] for c in categories], index=([0] + [c["id"] for c in categories]).index(product["category_id"]) if product["category_id"] in [c["id"] for c in categories] else 0, format_func=lambda x: "Select Category" if x == 0 else next((c["name"] for c in categories if c["id"] == x), str(x)))
                            new_stock = st.number_input("Stock", min_value=0, value=product["stock"], step=1)
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Product"):
                                    data = {"name": new_name, "description": new_description, "price": new_price, "stock": new_stock}
                                    if new_expiry:
                                        data["expiry_date"] = str(new_expiry)
                                    if new_company > 0:
                                        data["company_id"] = new_company
                                    if new_category > 0:
                                        data["category_id"] = new_category
                                    resp = make_request("PUT", f"/products/products/{selected_id}", data)
                                    if resp and resp.status_code == 200:
                                        st.success("Product updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete Product", type="secondary"):
                                    resp = make_request("DELETE", f"/products/products/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("Product deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No products found")
    else:
        st.error("Failed to fetch products")

with tabs[4]:
    st.header("Inventory Logs CRUD")
    
    response_products = make_request("GET", "/products/products")
    products = response_products.json() if response_products and response_products.status_code == 200 else []
    
    with st.expander("Add New Inventory Log"):
        with st.form("add_log"):
            product_id = st.selectbox("Product *", [p["id"] for p in products], format_func=lambda x: next((p["name"] for p in products if p["id"] == x), str(x)))
            quantity_change = st.number_input("Quantity Change *", value=0, step=1)
            change_type = st.selectbox("Change Type", ["restock", "sale", "return", "adjustment", "damaged"])
            notes = st.text_area("Notes", placeholder="Enter any notes")
            
            if st.form_submit_button("Create Log"):
                if product_id:
                    data = {"product_id": product_id, "quantity_change": quantity_change, "change_type": change_type, "notes": notes}
                    response = make_request("POST", "/products/inventory-logs", data)
                    if response and response.status_code == 200:
                        st.success("Inventory log created successfully!")
                        st.rerun()
                    else:
                        error_detail = response.json().get("detail", "Failed to create inventory log") if response else "Connection error"
                        st.error(error_detail)
                else:
                    st.warning("Product is required")
    
    st.subheader("All Inventory Logs")
    if st.button("Refresh Logs"):
        st.rerun()
    
    response = make_request("GET", "/products/inventory-logs")
    if response and response.status_code == 200:
        logs = response.json()
        if logs:
            df = pd.DataFrame(logs)
            st.dataframe(df, use_container_width=True)
            
            st.subheader("Delete Log")
            log_ids = [l["id"] for l in logs]
            selected_id = st.selectbox("Select Log ID to Delete", log_ids, key="log_select")
            
            if st.button("Delete Log", type="secondary"):
                resp = make_request("DELETE", f"/products/inventory-logs/{selected_id}")
                if resp and resp.status_code == 200:
                    st.success("Log deleted!")
                    st.rerun()
                else:
                    st.error("Failed to delete log")
        else:
            st.info("No inventory logs found")
    else:
        st.error("Failed to fetch inventory logs")

st.markdown("---")
st.caption("Products Management - PostgreSQL Database")
