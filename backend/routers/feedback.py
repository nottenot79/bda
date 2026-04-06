from fastapi import APIRouter, HTTPException
from typing import List
from database import mongodb
from models.feedback import (
    Rating, RatingCreate,
    Complaint, ComplaintCreate,
    Review, ReviewCreate,
    SupportTicket, SupportTicketCreate
)

router = APIRouter(prefix="/feedback", tags=["Feedback"])


@router.post("/ratings", response_model=Rating)
def create_rating(rating: RatingCreate):
    result = mongodb.create_rating(rating)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/ratings", response_model=List[Rating])
def get_ratings():
    return mongodb.get_ratings()


@router.get("/ratings/{rating_id}")
def get_rating(rating_id: str):
    rating = mongodb.get_rating(rating_id)
    if not rating:
        raise HTTPException(status_code=404, detail="Rating not found")
    return rating


@router.put("/ratings/{rating_id}", response_model=Rating)
def update_rating(rating_id: str, rating: RatingCreate):
    updated = mongodb.update_rating(rating_id, rating)
    if not updated:
        raise HTTPException(status_code=404, detail="Rating not found")
    return updated


@router.delete("/ratings/{rating_id}")
def delete_rating(rating_id: str):
    if not mongodb.delete_rating(rating_id):
        raise HTTPException(status_code=404, detail="Rating not found")
    return {"message": "Rating deleted"}


@router.post("/complaints", response_model=Complaint)
def create_complaint(complaint: ComplaintCreate):
    result = mongodb.create_complaint(complaint)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/complaints", response_model=List[Complaint])
def get_complaints():
    return mongodb.get_complaints()


@router.get("/complaints/{complaint_id}")
def get_complaint(complaint_id: str):
    complaint = mongodb.get_complaint(complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint


@router.put("/complaints/{complaint_id}", response_model=Complaint)
def update_complaint(complaint_id: str, complaint: ComplaintCreate):
    updated = mongodb.update_complaint(complaint_id, complaint)
    if not updated:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return updated


@router.delete("/complaints/{complaint_id}")
def delete_complaint(complaint_id: str):
    if not mongodb.delete_complaint(complaint_id):
        raise HTTPException(status_code=404, detail="Complaint not found")
    return {"message": "Complaint deleted"}


@router.post("/reviews", response_model=Review)
def create_review(review: ReviewCreate):
    result = mongodb.create_review(review)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/reviews", response_model=List[Review])
def get_reviews():
    return mongodb.get_reviews()


@router.get("/reviews/{review_id}")
def get_review(review_id: str):
    review = mongodb.get_review(review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.put("/reviews/{review_id}", response_model=Review)
def update_review(review_id: str, review: ReviewCreate):
    updated = mongodb.update_review(review_id, review)
    if not updated:
        raise HTTPException(status_code=404, detail="Review not found")
    return updated


@router.delete("/reviews/{review_id}")
def delete_review(review_id: str):
    if not mongodb.delete_review(review_id):
        raise HTTPException(status_code=404, detail="Review not found")
    return {"message": "Review deleted"}


@router.post("/support-tickets", response_model=SupportTicket)
def create_ticket(ticket: SupportTicketCreate):
    result = mongodb.create_ticket(ticket)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/support-tickets", response_model=List[SupportTicket])
def get_tickets():
    return mongodb.get_tickets()


@router.get("/support-tickets/{ticket_id}")
def get_ticket(ticket_id: str):
    ticket = mongodb.get_ticket(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.put("/support-tickets/{ticket_id}", response_model=SupportTicket)
def update_ticket(ticket_id: str, ticket: SupportTicketCreate):
    updated = mongodb.update_ticket(ticket_id, ticket)
    if not updated:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return updated


@router.delete("/support-tickets/{ticket_id}")
def delete_ticket(ticket_id: str):
    if not mongodb.delete_ticket(ticket_id):
        raise HTTPException(status_code=404, detail="Ticket not found")
    return {"message": "Ticket deleted"}
