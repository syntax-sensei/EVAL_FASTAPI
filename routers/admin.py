from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas

router = APIRouter(
    prefix="/admin",
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/theaters/", response_model=schemas.Theater)
def create_theater(theater: schemas.Theater, db: Session = Depends(get_db)):
    db_theater = models.Theater(id=theater.id)
    db.add(db_theater)
    db.commit()
    db.refresh(db_theater)
    return db_theater

@router.post("/theaters/{theater_id}/screens/", response_model=schemas.Screen)
def create_screen(theater_id: int, screen: schemas.ScreenCreate, db: Session = Depends(get_db)):
    db_screen = models.Screen(theater_id=theater_id, name=screen.name)
    db.add(db_screen)
    db.commit()
    db.refresh(db_screen)
    return db_screen

@router.post("/movies/", response_model=schemas.Movie)
def create_movie(movie: schemas.MovieCreate, db: Session = Depends(get_db)):
    db_movie = models.Movie(title=movie.title, desc=movie.desc, duration=movie.duration)
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie
