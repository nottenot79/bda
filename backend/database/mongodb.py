from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime
from config import config
from models.feedback import (
    Rating, RatingCreate,
    Complaint, ComplaintCreate,
    Review, ReviewCreate,
    SupportTicket, SupportTicketCreate
)

client = MongoClient(config.mongodb.url)
db = client[config.mongodb.database]

ratings_collection = db["ratings"]
complaints_collection = db["complaints"]
reviews_collection = db["reviews"]
support_tickets_collection = db["support_tickets"]


def get_mongo_db():
    return db


def _to_dict(data) -> dict:
    data["id"] = str(data.pop("_id"))
    return data


def create_rating(rating: RatingCreate) -> Rating:
    doc = {
        "product_id": rating.product_id,
        "user_id": rating.user_id,
        "stars": rating.stars,
        "comment": rating.comment,
        "created_at": datetime.utcnow()
    }
    result = ratings_collection.insert_one(doc)
    doc["_id"] = result.inserted_id
    return Rating(**_to_dict(doc))


def get_ratings() -> list:
    docs = ratings_collection.find().sort("created_at", -1)
    return [Rating(**_to_dict({**doc, "_id": doc["_id"]})) for doc in docs]


def get_rating(rating_id: str) -> Rating:
    try:
        doc = ratings_collection.find_one({"_id": ObjectId(rating_id)})
        if doc:
            return Rating(**_to_dict(doc))
        return None
    except:
        return None


def update_rating(rating_id: str, rating: RatingCreate) -> Rating:
    try:
        doc = ratings_collection.find_one_and_update(
            {"_id": ObjectId(rating_id)},
            {"$set": {
                "product_id": rating.product_id,
                "user_id": rating.user_id,
                "stars": rating.stars,
                "comment": rating.comment
            }},
            return_document=True
        )
        if doc:
            return Rating(**_to_dict(doc))
        return None
    except:
        return None


def delete_rating(rating_id: str) -> bool:
    try:
        result = ratings_collection.delete_one({"_id": ObjectId(rating_id)})
        return result.deleted_count > 0
    except:
        return False


def create_complaint(complaint: ComplaintCreate) -> Complaint:
    doc = {
        "product_id": complaint.product_id,
        "user_id": complaint.user_id,
        "subject": complaint.subject,
        "description": complaint.description,
        "status": complaint.status.value,
        "created_at": datetime.utcnow()
    }
    result = complaints_collection.insert_one(doc)
    doc["_id"] = result.inserted_id
    return Complaint(**_to_dict(doc))


def get_complaints() -> list:
    docs = complaints_collection.find().sort("created_at", -1)
    return [Complaint(**_to_dict({**doc, "_id": doc["_id"]})) for doc in docs]


def get_complaint(complaint_id: str) -> Complaint:
    try:
        doc = complaints_collection.find_one({"_id": ObjectId(complaint_id)})
        if doc:
            return Complaint(**_to_dict(doc))
        return None
    except:
        return None


def update_complaint(complaint_id: str, complaint: ComplaintCreate) -> Complaint:
    try:
        doc = complaints_collection.find_one_and_update(
            {"_id": ObjectId(complaint_id)},
            {"$set": {
                "product_id": complaint.product_id,
                "user_id": complaint.user_id,
                "subject": complaint.subject,
                "description": complaint.description,
                "status": complaint.status.value
            }},
            return_document=True
        )
        if doc:
            return Complaint(**_to_dict(doc))
        return None
    except:
        return None


def delete_complaint(complaint_id: str) -> bool:
    try:
        result = complaints_collection.delete_one({"_id": ObjectId(complaint_id)})
        return result.deleted_count > 0
    except:
        return False


def create_review(review: ReviewCreate) -> Review:
    doc = {
        "product_id": review.product_id,
        "user_id": review.user_id,
        "title": review.title,
        "content": review.content,
        "upvotes": review.upvotes,
        "created_at": datetime.utcnow()
    }
    result = reviews_collection.insert_one(doc)
    doc["_id"] = result.inserted_id
    return Review(**_to_dict(doc))


def get_reviews() -> list:
    docs = reviews_collection.find().sort("created_at", -1)
    return [Review(**_to_dict({**doc, "_id": doc["_id"]})) for doc in docs]


def get_review(review_id: str) -> Review:
    try:
        doc = reviews_collection.find_one({"_id": ObjectId(review_id)})
        if doc:
            return Review(**_to_dict(doc))
        return None
    except:
        return None


def update_review(review_id: str, review: ReviewCreate) -> Review:
    try:
        doc = reviews_collection.find_one_and_update(
            {"_id": ObjectId(review_id)},
            {"$set": {
                "product_id": review.product_id,
                "user_id": review.user_id,
                "title": review.title,
                "content": review.content,
                "upvotes": review.upvotes
            }},
            return_document=True
        )
        if doc:
            return Review(**_to_dict(doc))
        return None
    except:
        return None


def delete_review(review_id: str) -> bool:
    try:
        result = reviews_collection.delete_one({"_id": ObjectId(review_id)})
        return result.deleted_count > 0
    except:
        return False


def create_ticket(ticket: SupportTicketCreate) -> SupportTicket:
    doc = {
        "product_id": ticket.product_id,
        "user_id": ticket.user_id,
        "subject": ticket.subject,
        "message": ticket.message,
        "priority": ticket.priority.value,
        "status": ticket.status.value,
        "created_at": datetime.utcnow()
    }
    result = support_tickets_collection.insert_one(doc)
    doc["_id"] = result.inserted_id
    return SupportTicket(**_to_dict(doc))


def get_tickets() -> list:
    docs = support_tickets_collection.find().sort("created_at", -1)
    return [SupportTicket(**_to_dict({**doc, "_id": doc["_id"]})) for doc in docs]


def get_ticket(ticket_id: str) -> SupportTicket:
    try:
        doc = support_tickets_collection.find_one({"_id": ObjectId(ticket_id)})
        if doc:
            return SupportTicket(**_to_dict(doc))
        return None
    except:
        return None


def update_ticket(ticket_id: str, ticket: SupportTicketCreate) -> SupportTicket:
    try:
        doc = support_tickets_collection.find_one_and_update(
            {"_id": ObjectId(ticket_id)},
            {"$set": {
                "product_id": ticket.product_id,
                "user_id": ticket.user_id,
                "subject": ticket.subject,
                "message": ticket.message,
                "priority": ticket.priority.value,
                "status": ticket.status.value
            }},
            return_document=True
        )
        if doc:
            return SupportTicket(**_to_dict(doc))
        return None
    except:
        return None


def delete_ticket(ticket_id: str) -> bool:
    try:
        result = support_tickets_collection.delete_one({"_id": ObjectId(ticket_id)})
        return result.deleted_count > 0
    except:
        return False
