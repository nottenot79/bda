import streamlit as st
import requests
import pandas as pd
import time

import os
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

st.set_page_config(page_title="Dashboard", layout="wide")

st.title("Unified Dashboard")
st.markdown("Data from both PostgreSQL and MongoDB databases using **Threading**")

def make_request(method, endpoint, data=None):
    url = f"{API_BASE_URL}{endpoint}"
    try:
        if method == "GET":
            return requests.get(url, timeout=15)
        elif method == "POST":
            return requests.post(url, json=data, timeout=15)
    except Exception as e:
        return None

col1, col2, col3 = st.columns(3)
col4, col5, col6 = st.columns(3)

with st.spinner("Fetching summary data via threading..."):
    start_time = time.time()
    response = make_request("GET", "/dashboard/summary")
    elapsed_time = time.time() - start_time

if response and response.status_code == 200:
    summary = response.json()
    
    with col1:
        st.metric("Products", summary.get("products_count", 0))
    with col2:
        st.metric("Users", summary.get("users_count", 0))
    with col3:
        st.metric("Average Rating", f"{summary.get('average_rating', 0):.1f}")
    with col4:
        st.metric("Total Reviews", summary.get("total_reviews", 0))
    with col5:
        st.metric("Open Complaints", summary.get("open_complaints", 0), delta=None)
    with col6:
        st.metric("Open Tickets", summary.get("open_tickets", 0))
    
    st.info(f"Data fetched in {elapsed_time:.2f} seconds using ThreadPoolExecutor with 4 workers")
else:
    st.error("Failed to fetch summary data")

st.markdown("---")

tabs = st.tabs(["Products with Feedback", "All Data", "Ratings & Reviews", "Complaints & Tickets"])

with tabs[0]:
    st.header("Products with Feedback Statistics")
    
    if st.button("Refresh Products with Feedback"):
        st.rerun()
    
    with st.spinner("Fetching products with feedback..."):
        response = make_request("GET", "/dashboard/products-with-feedback")
    
    if response and response.status_code == 200:
        data = response.json()
        products = data.get("products", [])
        
        if products:
            df = pd.DataFrame(products)
            
            display_cols = {
                "id": "ID",
                "name": "Product Name", 
                "price": "Price ($)",
                "stock": "Stock",
                "avg_rating": "Avg Rating",
                "review_count": "Reviews",
                "total_upvotes": "Upvotes",
                "open_complaints": "Open Complaints"
            }
            available_cols = [c for c in display_cols.keys() if c in df.columns]
            df_display = df[available_cols].rename(columns={c: display_cols[c] for c in available_cols})
            
            st.dataframe(df_display, use_container_width=True)
            
            st.subheader("Product Rating Distribution")
            if "avg_rating" in df.columns:
                rating_counts = df["avg_rating"].round().value_counts().sort_index()
                st.bar_chart(rating_counts)
        else:
            st.info("No products found")
    else:
        st.error("Failed to fetch products with feedback")

with tabs[1]:
    st.header("All Data from Both Databases")
    
    if st.button("Refresh All Data"):
        st.rerun()
    
    with st.spinner("Fetching all data from both databases..."):
        start_time = time.time()
        response = make_request("GET", "/dashboard/all")
        elapsed_time = time.time() - start_time
    
    if response and response.status_code == 200:
        data = response.json()
        
        st.success(f"All data fetched in {elapsed_time:.2f} seconds using parallel threading")
        
        subtabs = st.tabs(["Users", "Companies", "Categories", "Products", "Inventory Logs", "Ratings", "Complaints", "Reviews", "Tickets"])
        
        with subtabs[0]:
            st.subheader("Users (PostgreSQL)")
            users = data.get("users", [])
            if users:
                st.dataframe(pd.DataFrame(users), use_container_width=True)
            else:
                st.info("No users found")
        
        with subtabs[1]:
            st.subheader("Companies (PostgreSQL)")
            companies = data.get("companies", [])
            if companies:
                st.dataframe(pd.DataFrame(companies), use_container_width=True)
            else:
                st.info("No companies found")
        
        with subtabs[2]:
            st.subheader("Categories (PostgreSQL)")
            categories = data.get("categories", [])
            if categories:
                st.dataframe(pd.DataFrame(categories), use_container_width=True)
            else:
                st.info("No categories found")
        
        with subtabs[3]:
            st.subheader("Products (PostgreSQL)")
            products = data.get("products", [])
            if products:
                st.dataframe(pd.DataFrame(products), use_container_width=True)
            else:
                st.info("No products found")
        
        with subtabs[4]:
            st.subheader("Inventory Logs (PostgreSQL)")
            logs = data.get("inventory_logs", [])
            if logs:
                st.dataframe(pd.DataFrame(logs), use_container_width=True)
            else:
                st.info("No inventory logs found")
        
        with subtabs[5]:
            st.subheader("Ratings (MongoDB)")
            ratings = data.get("ratings", [])
            if ratings:
                st.dataframe(pd.DataFrame(ratings), use_container_width=True)
            else:
                st.info("No ratings found")
        
        with subtabs[6]:
            st.subheader("Complaints (MongoDB)")
            complaints = data.get("complaints", [])
            if complaints:
                st.dataframe(pd.DataFrame(complaints), use_container_width=True)
            else:
                st.info("No complaints found")
        
        with subtabs[7]:
            st.subheader("Reviews (MongoDB)")
            reviews = data.get("reviews", [])
            if reviews:
                st.dataframe(pd.DataFrame(reviews), use_container_width=True)
            else:
                st.info("No reviews found")
        
        with subtabs[8]:
            st.subheader("Support Tickets (MongoDB)")
            tickets = data.get("support_tickets", [])
            if tickets:
                st.dataframe(pd.DataFrame(tickets), use_container_width=True)
            else:
                st.info("No support tickets found")
    else:
        st.error("Failed to fetch all data")

with tabs[2]:
    st.header("Ratings and Reviews Analysis")
    
    with st.spinner("Fetching ratings and reviews..."):
        response = make_request("GET", "/dashboard/all")
    
    if response and response.status_code == 200:
        data = response.json()
        ratings = data.get("ratings", [])
        reviews = data.get("reviews", [])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Latest Ratings")
            if ratings:
                df_ratings = pd.DataFrame(ratings[:10])
                st.dataframe(df_ratings[["product_id", "user_id", "stars", "comment", "created_at"]], use_container_width=True)
            else:
                st.info("No ratings found")
        
        with col2:
            st.subheader("Latest Reviews")
            if reviews:
                df_reviews = pd.DataFrame(reviews[:10])
                st.dataframe(df_reviews[["product_id", "user_id", "title", "upvotes", "created_at"]], use_container_width=True)
            else:
                st.info("No reviews found")
        
        if ratings:
            st.subheader("Rating Distribution")
            df_ratings = pd.DataFrame(ratings)
            rating_dist = df_ratings["stars"].value_counts().sort_index()
            st.bar_chart(rating_dist)
    else:
        st.error("Failed to fetch ratings and reviews")

with tabs[3]:
    st.header("Complaints and Support Tickets")
    
    with st.spinner("Fetching complaints and tickets..."):
        response = make_request("GET", "/dashboard/all")
    
    if response and response.status_code == 200:
        data = response.json()
        complaints = data.get("complaints", [])
        tickets = data.get("support_tickets", [])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Complaints by Status")
            if complaints:
                df_complaints = pd.DataFrame(complaints)
                status_dist = df_complaints["status"].value_counts()
                st.bar_chart(status_dist)
                
                st.subheader("Latest Complaints")
                st.dataframe(df_complaints[["product_id", "user_id", "subject", "status", "created_at"]].head(10), use_container_width=True)
            else:
                st.info("No complaints found")
        
        with col2:
            st.subheader("Support Tickets by Priority")
            if tickets:
                df_tickets = pd.DataFrame(tickets)
                priority_dist = df_tickets["priority"].value_counts()
                st.bar_chart(priority_dist)
                
                st.subheader("Latest Tickets")
                st.dataframe(df_tickets[["product_id", "user_id", "subject", "priority", "status", "created_at"]].head(10), use_container_width=True)
            else:
                st.info("No support tickets found")
    else:
        st.error("Failed to fetch complaints and tickets")

st.markdown("---")
st.caption("Dashboard - Data fetched from PostgreSQL and MongoDB using ThreadPoolExecutor")
