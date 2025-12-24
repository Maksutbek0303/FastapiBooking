from fastapi import APIRouter, Depends, HTTPException
from booking_app.database.models import City
from booking_app.database.schema import CityInputSchema, CityOutSchema
from booking_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


city_router = APIRouter(prefix='/city', tags=['City'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@city_router.post('/', response_model=CityOutSchema)
async def create_city(city: CityInputSchema, db: Session = Depends(get_db)):
    city_db = City(**city.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return CityOutSchema

@city_router.get('/', response_model=List[CityOutSchema])
async def list_city(db: Session = Depends(get_db)):
    return db.query(City).all()


@city_router.get('/{city_id}/', response_model=CityOutSchema)
async def detail_city(city_id: int, db: Session = Depends(get_db)):
    city = db.query(City).filter(City.id==city_id).first()
    if not city:
        raise HTTPException(status_code=400, detail='no id')
    return city



@city_router.put("/{city_id}/", response_model=CityOutSchema)
async def update_city(city_id: int, city_data: CityInputSchema, db: Session = Depends(get_db)):
    city = db.query(City).filter(City.id == city_id).first()
    if not city:
        raise HTTPException(status_code=400, detail="City not found")

    for key, value in city_data.dict().items():
        setattr(city, key, value)

    db.commit()
    db.refresh(city)
    return city


@city_router.delete("/{city_id}/")
async def delete_city(city_id: int, db: Session = Depends(get_db)):
    city = db.query(City).filter(City.id == city_id).first()
    if not city:
        raise HTTPException(status_code=400, detail="city not found")

    db.delete(city)
    db.commit()
    return {"detail": "city deleted successfully"}