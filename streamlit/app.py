import streamlit as st
import requests
import os

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

st.set_page_config(
    page_title="Product Rating System",
    layout="wide"
)

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "Products", "Feedback", "Dashboard"]
)

st.sidebar.markdown("---")
st.sidebar.info("Product Rating System\n\nManage products, feedback, and view analytics.")

if page == "Home":
    st.title("Welcome to Product Rating System")
    st.markdown("""
    ### Manage your Products and Feedback
    
    This system allows you to:
    
    1. **Products Management** - Full CRUD for users, companies, categories, products, and inventory logs
    
    2. **Feedback Management** - Full CRUD for ratings, complaints, reviews, and support tickets
    
    3. **Dashboard** - View combined data from both databases using threading
    
    ---
    
    Use the navigation menu to get started.
    """)
    
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            st.success("Backend API is healthy")
        else:
            st.warning("Backend API returned non-200 status")
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to backend API. Make sure it's running.")
    except:
        st.error("Error connecting to backend API")

elif page == "Products":
    st.switch_page("pages/products.py")

elif page == "Feedback":
    st.switch_page("pages/feedback.py")

elif page == "Dashboard":
    st.switch_page("pages/dashboard.py")
