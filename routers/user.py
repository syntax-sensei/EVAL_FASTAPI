from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas

router = APIRouter(
    prefix="/user",
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()  

@router.get("/movies/", response_model=List[schemas.Movie])
def all_movies(db: Session = Depends(get_db)):
    return db.query(models.Movie).all()

@router.get("/movies/{movie_id}", response_model=schemas.Movie)
def get_movie(movie_id: int, db: Session = Depends(get_db)):

    movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")

    return movie

@router.get("/shows/", response_model=List[schemas.Show])
def all_shows(db: Session = Depends(get_db)):
    return db.query(models.Show).all()

@router.get("/shows/{show_id}", response_model=schemas.Show)
def get_show(show_id: int, db: Session = Depends(get_db)):

    show = db.query(models.Show).filter(models.Show.id == show_id).first()
    if not show:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Show not found")

    return show

@router.get("/shows/{show_id}/seats/", response_model=List[schemas.Seat])
def show_available_seats(show_id: int, db: Session = Depends(get_db)):
    show = db.query(models.Show).filter(models.Show.id == show_id).first()
    if not show:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Show not found")

    booked_seat_ids = db.query(models.Booking.seat_ids).filter(models.Booking.show_id == show_id).all()
    booked_seat_ids = [seat_id for sublist in booked_seat_ids for seat_id in sublist]

    available_seats = db.query(models.Seat).filter(
        models.Seat.screen_id == show.screen_id,
        models.Seat.id.in_(booked_seat_ids)
    ).all()

    return available_seats

@router.post("/bookings/", response_model=schemas.Booking)
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db)):
    show = db.query(models.Show).filter(models.Show.id == booking.show_id).first()
    if not show:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Show not found")

    seats = db.query(models.Seat).filter(models.Seat.id.in_(booking.seat_ids)).all()
    if len(seats) != len(booking.seat_ids):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="One or more seats not found")

    db_booking = models.Booking(
        user_name=booking.user_name,
        user_email=booking.user_email,
        show_id=booking.show_id,
        seat_ids=booking.seat_ids,
        timing=datetime.now(),
        price=show.price * len(seats)
    )
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

@router.get("/bookings/{booking_id}", response_model=schemas.Booking)
def get_booking(booking_id: int, db: Session = Depends(get_db)):

    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")

    return booking

@router.delete("/bookings/{booking_id}/", status_code=status.HTTP_204_NO_CONTENT)
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")
    db.delete(booking)
    db.commit()
    return {"detail": "Booking deleted successfully"}

