from fastapi import APIRouter, Depends, HTTPException
from booking_app.database.models import Service
from booking_app.database.schema import ServiceOutSchema, ServiceInputSchema
from booking_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


service_router = APIRouter(prefix='/service', tags=['Service'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@service_router.post('/', response_model=ServiceOutSchema)
async def create_service(service: ServiceInputSchema, db: Session = Depends(get_db)):
    service_db = Service(**service.dict())
    db.add(service_db)
    db.commit()
    db.refresh(service_db)
    return ServiceOutSchema

@service_router.get('/', response_model=List[ServiceOutSchema])
async def list_service(db: Session = Depends(get_db)):
    return db.query(Service).all()


@service_router.get('/{service_id}/', response_model=ServiceOutSchema)
async def detail_service(service_id: int, db: Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id==service_id).first()
    if not service:
        raise HTTPException(status_code=400, detail='no id')
    return service



@service_router.put("/{service_id}/", response_model=ServiceOutSchema)
async def update_service(service_id: int, service_data: ServiceInputSchema, db: Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id == service_id).first()
    if not service:
        raise HTTPException(status_code=400, detail="service not found")

    for key, value in service_data.dict().items():
        setattr(service, key, value)

    db.commit()
    db.refresh(service)
    return service


@service_router.delete("/{service_id}/")
async def delete_service(service_id: int, db: Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id == service_id).first()
    if not service:
        raise HTTPException(status_code=400, detail="service not found")

    db.delete(service)
    db.commit()
    return {"detail": "service deleted successfully"}