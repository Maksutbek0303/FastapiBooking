from fastapi import APIRouter, Depends, HTTPException
from booking_app.database.models import Country
from booking_app.database.schema import CountryOutSchema, CountryInputSchema
from booking_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

country_router = APIRouter(prefix='/country', tags=['Country'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@country_router.post('/', response_model=CountryOutSchema)
async def create_country(country: CountryInputSchema, db: Session = Depends(get_db)):
    country_db = Country(**country.dict())
    db.add(country_db)
    db.commit()
    db.refresh(country_db)
    return country_db


@country_router.get('/', response_model=List[CountryOutSchema])
async def list_country(db: Session = Depends(get_db)):
    return db.query(Country).all()


@country_router.get('/{country_id}/', response_model=CountryOutSchema)
async def detail_country(country_id: int, db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id==country_id).first()
    if not country:
        raise HTTPException(status_code=400, detail='no id')
    return country




@country_router.put("/{country_id}/", response_model=CountryOutSchema)
async def update_country(country_id: int, country_data: CountryInputSchema,db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id == country_id).first()
    if not country:
        raise HTTPException(status_code=400, detail="Country not found")

    for key, value in country_data.dict().items():
        setattr(country, key, value)

    db.commit()
    db.refresh(country)
    return country


@country_router.delete("/{country_id}/")
async def delete_country(country_id: int, db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id == country_id).first()
    if not country:
        raise HTTPException(status_code=400, detail="country not found")

    db.delete(country)
    db.commit()
    return {"detail": "country deleted successfully"}