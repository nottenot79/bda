from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class ComplaintStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in-progress"
    RESOLVED = "resolved"


class TicketPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TicketStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in-progress"
    RESOLVED = "resolved"
    CLOSED = "closed"


class RatingBase(BaseModel):
    product_id: int
    user_id: int
    stars: int = Field(ge=1, le=5)
    comment: Optional[str] = None


class RatingCreate(RatingBase):
    pass


class Rating(RatingBase):
    id: str
    created_at: datetime

    class Config:
        populate_by_name = True


class ComplaintBase(BaseModel):
    product_id: int
    user_id: int
    subject: str
    description: str
    status: ComplaintStatus = ComplaintStatus.OPEN


class ComplaintCreate(ComplaintBase):
    pass


class Complaint(ComplaintBase):
    id: str
    created_at: datetime

    class Config:
        populate_by_name = True


class ReviewBase(BaseModel):
    product_id: int
    user_id: int
    title: str
    content: str
    upvotes: int = 0


class ReviewCreate(ReviewBase):
    pass


class Review(ReviewBase):
    id: str
    created_at: datetime

    class Config:
        populate_by_name = True


class SupportTicketBase(BaseModel):
    product_id: int
    user_id: int
    subject: str
    message: str
    priority: TicketPriority = TicketPriority.MEDIUM
    status: TicketStatus = TicketStatus.OPEN


class SupportTicketCreate(SupportTicketBase):
    pass


class SupportTicket(SupportTicketBase):
    id: str
    created_at: datetime

    class Config:
        populate_by_name = True
