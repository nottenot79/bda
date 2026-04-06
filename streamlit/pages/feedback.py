import streamlit as st
import requests
import pandas as pd

import os
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

st.set_page_config(page_title="Feedback Management", layout="wide")

st.title("Feedback Management")
st.markdown("Full CRUD for Feedback Database (MongoDB)")

tabs = st.tabs(["Ratings", "Complaints", "Reviews", "Support Tickets"])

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

response_products = make_request("GET", "/products/products")
response_users = make_request("GET", "/products/users")
products = response_products.json() if response_products and response_products.status_code == 200 else []
users = response_users.json() if response_users and response_users.status_code == 200 else []

product_options = {p["id"]: p["name"] for p in products}
user_options = {u["id"]: u["name"] for u in users}

with tabs[0]:
    st.header("Ratings CRUD")
    
    with st.expander("Add New Rating"):
        with st.form("add_rating"):
            product_id = st.selectbox("Product *", list(product_options.keys()), format_func=lambda x: product_options.get(x, f"Product {x}"))
            user_id = st.selectbox("User *", list(user_options.keys()), format_func=lambda x: user_options.get(x, f"User {x}"))
            stars = st.slider("Stars", 1, 5, 5)
            comment = st.text_area("Comment", placeholder="Enter your comment")
            
            if st.form_submit_button("Create Rating"):
                if product_id and user_id:
                    response = make_request("POST", "/feedback/ratings", {"product_id": product_id, "user_id": user_id, "stars": stars, "comment": comment})
                    if response and response.status_code == 200:
                        st.success("Rating created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create rating")
                else:
                    st.warning("Product and User are required")
    
    st.subheader("All Ratings")
    if st.button("Refresh Ratings"):
        st.rerun()
    
    response = make_request("GET", "/feedback/ratings")
    if response and response.status_code == 200:
        ratings = response.json()
        if ratings:
            df = pd.DataFrame(ratings)
            df_display = df.copy()
            if "product_id" in df_display.columns:
                df_display["product_name"] = df_display["product_id"].map(product_options)
            if "user_id" in df_display.columns:
                df_display["user_name"] = df_display["user_id"].map(user_options)
            st.dataframe(df_display, use_container_width=True)
            
            st.subheader("Update / Delete Rating")
            rating_ids = [r["id"] for r in ratings]
            selected_id = st.selectbox("Select Rating ID", rating_ids, key="rating_select")
            
            if selected_id:
                rating = next((r for r in ratings if r["id"] == selected_id), None)
                if rating:
                    with st.expander("Edit Rating"):
                        with st.form("update_rating"):
                            new_product_id = st.selectbox("Product", list(product_options.keys()), index=list(product_options.keys()).index(rating["product_id"]) if rating["product_id"] in product_options else 0, format_func=lambda x: product_options.get(x, f"Product {x}"))
                            new_user_id = st.selectbox("User", list(user_options.keys()), index=list(user_options.keys()).index(rating["user_id"]) if rating["user_id"] in user_options else 0, format_func=lambda x: user_options.get(x, f"User {x}"))
                            new_stars = st.slider("Stars", 1, 5, rating["stars"])
                            new_comment = st.text_area("Comment", value=rating["comment"] or "")
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Rating"):
                                    resp = make_request("PUT", f"/feedback/ratings/{selected_id}", {"product_id": new_product_id, "user_id": new_user_id, "stars": new_stars, "comment": new_comment})
                                    if resp and resp.status_code == 200:
                                        st.success("Rating updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete Rating", type="secondary"):
                                    resp = make_request("DELETE", f"/feedback/ratings/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("Rating deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No ratings found")
    else:
        st.error("Failed to fetch ratings")

with tabs[1]:
    st.header("Complaints CRUD")
    
    with st.expander("Add New Complaint"):
        with st.form("add_complaint"):
            product_id = st.selectbox("Product *", list(product_options.keys()), format_func=lambda x: product_options.get(x, f"Product {x}"), key="complaint_product")
            user_id = st.selectbox("User *", list(user_options.keys()), format_func=lambda x: user_options.get(x, f"User {x}"), key="complaint_user")
            subject = st.text_input("Subject *", placeholder="Enter subject")
            description = st.text_area("Description *", placeholder="Enter description")
            status = st.selectbox("Status", ["open", "in-progress", "resolved"])
            
            if st.form_submit_button("Create Complaint"):
                if product_id and user_id and subject and description:
                    response = make_request("POST", "/feedback/complaints", {"product_id": product_id, "user_id": user_id, "subject": subject, "description": description, "status": status})
                    if response and response.status_code == 200:
                        st.success("Complaint created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create complaint")
                else:
                    st.warning("Product, User, Subject, and Description are required")
    
    st.subheader("All Complaints")
    if st.button("Refresh Complaints"):
        st.rerun()
    
    response = make_request("GET", "/feedback/complaints")
    if response and response.status_code == 200:
        complaints = response.json()
        if complaints:
            df = pd.DataFrame(complaints)
            df_display = df.copy()
            if "product_id" in df_display.columns:
                df_display["product_name"] = df_display["product_id"].map(product_options)
            if "user_id" in df_display.columns:
                df_display["user_name"] = df_display["user_id"].map(user_options)
            st.dataframe(df_display, use_container_width=True)
            
            st.subheader("Update / Delete Complaint")
            complaint_ids = [c["id"] for c in complaints]
            selected_id = st.selectbox("Select Complaint ID", complaint_ids, key="complaint_select")
            
            if selected_id:
                complaint = next((c for c in complaints if c["id"] == selected_id), None)
                if complaint:
                    with st.expander("Edit Complaint"):
                        with st.form("update_complaint"):
                            new_product_id = st.selectbox("Product", list(product_options.keys()), index=list(product_options.keys()).index(complaint["product_id"]) if complaint["product_id"] in product_options else 0, format_func=lambda x: product_options.get(x, f"Product {x}"), key="edit_complaint_product")
                            new_user_id = st.selectbox("User", list(user_options.keys()), index=list(user_options.keys()).index(complaint["user_id"]) if complaint["user_id"] in user_options else 0, format_func=lambda x: user_options.get(x, f"User {x}"), key="edit_complaint_user")
                            new_subject = st.text_input("Subject", value=complaint["subject"])
                            new_description = st.text_area("Description", value=complaint["description"])
                            new_status = st.selectbox("Status", ["open", "in-progress", "resolved"], index=["open", "in-progress", "resolved"].index(complaint["status"]) if complaint["status"] in ["open", "in-progress", "resolved"] else 0)
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Complaint"):
                                    resp = make_request("PUT", f"/feedback/complaints/{selected_id}", {"product_id": new_product_id, "user_id": new_user_id, "subject": new_subject, "description": new_description, "status": new_status})
                                    if resp and resp.status_code == 200:
                                        st.success("Complaint updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete Complaint", type="secondary"):
                                    resp = make_request("DELETE", f"/feedback/complaints/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("Complaint deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No complaints found")
    else:
        st.error("Failed to fetch complaints")

with tabs[2]:
    st.header("Reviews CRUD")
    
    with st.expander("Add New Review"):
        with st.form("add_review"):
            product_id = st.selectbox("Product *", list(product_options.keys()), format_func=lambda x: product_options.get(x, f"Product {x}"), key="review_product")
            user_id = st.selectbox("User *", list(user_options.keys()), format_func=lambda x: user_options.get(x, f"User {x}"), key="review_user")
            title = st.text_input("Title *", placeholder="Enter review title")
            content = st.text_area("Content *", placeholder="Enter review content")
            upvotes = st.number_input("Upvotes", min_value=0, value=0, step=1)
            
            if st.form_submit_button("Create Review"):
                if product_id and user_id and title and content:
                    response = make_request("POST", "/feedback/reviews", {"product_id": product_id, "user_id": user_id, "title": title, "content": content, "upvotes": upvotes})
                    if response and response.status_code == 200:
                        st.success("Review created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create review")
                else:
                    st.warning("Product, User, Title, and Content are required")
    
    st.subheader("All Reviews")
    if st.button("Refresh Reviews"):
        st.rerun()
    
    response = make_request("GET", "/feedback/reviews")
    if response and response.status_code == 200:
        reviews = response.json()
        if reviews:
            df = pd.DataFrame(reviews)
            df_display = df.copy()
            if "product_id" in df_display.columns:
                df_display["product_name"] = df_display["product_id"].map(product_options)
            if "user_id" in df_display.columns:
                df_display["user_name"] = df_display["user_id"].map(user_options)
            st.dataframe(df_display, use_container_width=True)
            
            st.subheader("Update / Delete Review")
            review_ids = [r["id"] for r in reviews]
            selected_id = st.selectbox("Select Review ID", review_ids, key="review_select")
            
            if selected_id:
                review = next((r for r in reviews if r["id"] == selected_id), None)
                if review:
                    with st.expander("Edit Review"):
                        with st.form("update_review"):
                            new_product_id = st.selectbox("Product", list(product_options.keys()), index=list(product_options.keys()).index(review["product_id"]) if review["product_id"] in product_options else 0, format_func=lambda x: product_options.get(x, f"Product {x}"), key="edit_review_product")
                            new_user_id = st.selectbox("User", list(user_options.keys()), index=list(user_options.keys()).index(review["user_id"]) if review["user_id"] in user_options else 0, format_func=lambda x: user_options.get(x, f"User {x}"), key="edit_review_user")
                            new_title = st.text_input("Title", value=review["title"])
                            new_content = st.text_area("Content", value=review["content"])
                            new_upvotes = st.number_input("Upvotes", min_value=0, value=review["upvotes"], step=1)
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Review"):
                                    resp = make_request("PUT", f"/feedback/reviews/{selected_id}", {"product_id": new_product_id, "user_id": new_user_id, "title": new_title, "content": new_content, "upvotes": new_upvotes})
                                    if resp and resp.status_code == 200:
                                        st.success("Review updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete Review", type="secondary"):
                                    resp = make_request("DELETE", f"/feedback/reviews/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("Review deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No reviews found")
    else:
        st.error("Failed to fetch reviews")

with tabs[3]:
    st.header("Support Tickets CRUD")
    
    with st.expander("Add New Ticket"):
        with st.form("add_ticket"):
            product_id = st.selectbox("Product *", list(product_options.keys()), format_func=lambda x: product_options.get(x, f"Product {x}"), key="ticket_product")
            user_id = st.selectbox("User *", list(user_options.keys()), format_func=lambda x: user_options.get(x, f"User {x}"), key="ticket_user")
            subject = st.text_input("Subject *", placeholder="Enter ticket subject")
            message = st.text_area("Message *", placeholder="Enter message")
            priority = st.selectbox("Priority", ["low", "medium", "high"])
            status = st.selectbox("Status", ["open", "in-progress", "resolved", "closed"])
            
            if st.form_submit_button("Create Ticket"):
                if product_id and user_id and subject and message:
                    response = make_request("POST", "/feedback/support-tickets", {"product_id": product_id, "user_id": user_id, "subject": subject, "message": message, "priority": priority, "status": status})
                    if response and response.status_code == 200:
                        st.success("Support ticket created successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to create ticket")
                else:
                    st.warning("Product, User, Subject, and Message are required")
    
    st.subheader("All Support Tickets")
    if st.button("Refresh Tickets"):
        st.rerun()
    
    response = make_request("GET", "/feedback/support-tickets")
    if response and response.status_code == 200:
        tickets = response.json()
        if tickets:
            df = pd.DataFrame(tickets)
            df_display = df.copy()
            if "product_id" in df_display.columns:
                df_display["product_name"] = df_display["product_id"].map(product_options)
            if "user_id" in df_display.columns:
                df_display["user_name"] = df_display["user_id"].map(user_options)
            st.dataframe(df_display, use_container_width=True)
            
            st.subheader("Update / Delete Ticket")
            ticket_ids = [t["id"] for t in tickets]
            selected_id = st.selectbox("Select Ticket ID", ticket_ids, key="ticket_select")
            
            if selected_id:
                ticket = next((t for t in tickets if t["id"] == selected_id), None)
                if ticket:
                    with st.expander("Edit Ticket"):
                        with st.form("update_ticket"):
                            new_product_id = st.selectbox("Product", list(product_options.keys()), index=list(product_options.keys()).index(ticket["product_id"]) if ticket["product_id"] in product_options else 0, format_func=lambda x: product_options.get(x, f"Product {x}"), key="edit_ticket_product")
                            new_user_id = st.selectbox("User", list(user_options.keys()), index=list(user_options.keys()).index(ticket["user_id"]) if ticket["user_id"] in user_options else 0, format_func=lambda x: user_options.get(x, f"User {x}"), key="edit_ticket_user")
                            new_subject = st.text_input("Subject", value=ticket["subject"])
                            new_message = st.text_area("Message", value=ticket["message"])
                            new_priority = st.selectbox("Priority", ["low", "medium", "high"], index=["low", "medium", "high"].index(ticket["priority"]) if ticket["priority"] in ["low", "medium", "high"] else 1)
                            new_status = st.selectbox("Status", ["open", "in-progress", "resolved", "closed"], index=["open", "in-progress", "resolved", "closed"].index(ticket["status"]) if ticket["status"] in ["open", "in-progress", "resolved", "closed"] else 0)
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Ticket"):
                                    resp = make_request("PUT", f"/feedback/support-tickets/{selected_id}", {"product_id": new_product_id, "user_id": new_user_id, "subject": new_subject, "message": new_message, "priority": new_priority, "status": new_status})
                                    if resp and resp.status_code == 200:
                                        st.success("Ticket updated!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to update")
                            with col2:
                                if st.form_submit_button("Delete Ticket", type="secondary"):
                                    resp = make_request("DELETE", f"/feedback/support-tickets/{selected_id}")
                                    if resp and resp.status_code == 200:
                                        st.success("Ticket deleted!")
                                        st.rerun()
                                    else:
                                        st.error("Failed to delete")
        else:
            st.info("No support tickets found")
    else:
        st.error("Failed to fetch support tickets")

st.markdown("---")
st.caption("Feedback Management - MongoDB Database")
