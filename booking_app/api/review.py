from fastapi import APIRouter, Depends, HTTPException
from booking_app.database.models import Review
from booking_app.database.schema import RoomOutSchema, RoomInputSchema, ReviewOutSchema
from booking_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

review_router = APIRouter(prefix='/review', tags=['Review'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post('/', response_model=RoomOutSchema)
async def create_review(review: RoomInputSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return ReviewOutSchema

@review_router.get('/', response_model=List[ReviewOutSchema])
async def list_review(db: Session = Depends(get_db)):
    return db.query(Review).all()


@review_router.get('/{review_id}/', response_model=ReviewOutSchema)
async def detail_review(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id==review_id).first()
    if not review:
        raise HTTPException(status_code=400, detail='no id')
    return review

@review_router.put('/{review_id}/', response_model=ReviewOutSchema)
async def update_review(review_id: int, review_data: RoomInputSchema, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id==review_id).first()
    if not review:
        raise HTTPException(status_code=400, detail='no id')
    for key, value in review_data.dict().items():
        setattr(review, key, value)

    db.commit()
    db.refresh(review)
    return review

@review_router.delete('/{review_id}/')
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id==review_id).first()
    if not review:
        raise HTTPException(status_code=400, detail='no id')

    db.delete(review)
    db.commit()
    return {'message': 'review delete successfully'}












