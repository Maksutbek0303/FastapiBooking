from fastapi import FastAPI
from booking_app.api import (country, users, city,
                             service, hotel, room, review,
                             booking_crud, auth)
from booking_app.admin.setup import setup_admin
import uvicorn



booking = FastAPI(title='booking Project')

booking.include_router(country.country_router)
booking.include_router(users.users_router)
booking.include_router(city.city_router)
booking.include_router(service.service_router)
booking.include_router(hotel.hotel_router)
booking.include_router(room.room_router)
booking.include_router(review.review_router)
booking.include_router(booking_crud.booking_router)
booking.include_router(auth.auth_router)
setup_admin(booking)




if __name__ == '__main__':
    uvicorn.run(booking, host='127.0.0.1', port=8000)