from fastapi import APIRouter, Depends, HTTPException
from booking_app.database.models import Room
from booking_app.database.schema import RoomOutSchema, RoomInputSchema
from booking_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


room_router = APIRouter(prefix='/room', tags=['Room'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@room_router.post('/', response_model=RoomOutSchema)
async def create_room(room: RoomInputSchema, db: Session = Depends(get_db)):
    room_db = Room(**room.dict())
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return RoomOutSchema


@room_router.get('/', response_model=List[RoomOutSchema])
async def list_room(db: Session = Depends(get_db)):
    return db.query(Room).all()


@room_router.get('/{room_id}/', response_model=RoomOutSchema)
async def detail_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id==room_id).first()
    if not room:
        raise HTTPException(status_code=400, detail='no id')
    return room


@room_router.put('/{room_id}/', response_model=RoomOutSchema)
async def update_room(room_id: int, room_data: RoomInputSchema, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id==room_id).first()
    if not room:
        raise HTTPException(status_code=400, detail='no id')

    for key, value in room_data.dict().items():
        setattr(room, key, value)

    db.commit()
    db.refresh(room)
    return room

@room_router.delete('/{room_id}/')
async def delete_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id==room_id).first()
    if not room:
        raise HTTPException(status_code=400, detail='no id')

    db.delete(room)
    db.commit()
    return {'detail': 'room delete successfully'}









