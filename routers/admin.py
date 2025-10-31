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
def create_theater(theater: schemas.TheaterCreate, db: Session = Depends(get_db)):
    db_theater = models.Theater(name=theater.name)
    db.add(db_theater)
    db.commit()
    db.refresh(db_theater)
    return db_theater

@router.put("/theaters/{theater_id}/", response_model=schemas.Theater)
def update_theater(theater_id: int, theater: schemas.TheaterCreate, db: Session = Depends(get_db)):
    db_theater = db.query(models.Theater).filter(models.Theater.id == theater_id).first()
    if not db_theater:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Theater not found")
    db_theater.name = theater.name
    db.commit()
    db.refresh(db_theater)
    return db_theater

@router.delete("/theaters/{theater_id}/", status_code=status.HTTP_204_NO_CONTENT)
def delete_theater(theater_id: int, db: Session = Depends(get_db)):
    db_theater = db.query(models.Theater).filter(models.Theater.id == theater_id).first()
    if not db_theater:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Theater not found")
    db.delete(db_theater)
    db.commit()
    return

@router.post("/theaters/{theater_id}/screens/", response_model=schemas.Screen)
def create_screen(theater_id: int, screen: schemas.ScreenCreate, db: Session = Depends(get_db)):
    db_screen = models.Screen(theater_id=theater_id, name=screen.name)
    db.add(db_screen)
    db.commit()
    db.refresh(db_screen)
    return db_screen

@router.put("/screens/{screen_id}/", response_model=schemas.Screen)
def update_screen(screen_id: int, screen: schemas.ScreenCreate, db: Session = Depends(get_db)):
    db_screen = db.query(models.Screen).filter(models.Screen.id == screen_id).first()
    if not db_screen:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Screen not found")
    db_screen.name = screen.name
    db.commit()
    db.refresh(db_screen)
    return db_screen

@router.delete("/screens/{screen_id}/", status_code=status.HTTP_204_NO_CONTENT)
def delete_screen(screen_id: int, db: Session = Depends(get_db)):
    db_screen = db.query(models.Screen).filter(models.Screen.id == screen_id).first()
    if not db_screen:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Screen not found")
    db.delete(db_screen)
    db.commit()
    return

@router.post("/movies/", response_model=schemas.Movie)
def create_movie(movie: schemas.MovieCreate, db: Session = Depends(get_db)):
    db_movie = models.Movie(title=movie.title, desc=movie.desc, duration=movie.duration)
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

@router.put("/movies/{movie_id}/", response_model=schemas.Movie)
def update_movie(movie_id: int, movie: schemas.MovieCreate, db: Session = Depends(get_db)):
    db_movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()
    if not db_movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    db_movie.title = movie.title
    db_movie.desc = movie.desc
    db_movie.duration = movie.duration
    db.commit()
    db.refresh(db_movie)
    return db_movie

@router.delete("/movies/{movie_id}/", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    db_movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()
    if not db_movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    db.delete(db_movie)
    db.commit()
    return

@router.post("/shows/", response_model=schemas.Show)
def create_show(show: schemas.ShowCreate, db: Session = Depends(get_db)):

    if not db.query(models.Movie).filter(models.Movie.id == show.movie_id).first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")

    if not db.query(models.Screen).filter(models.Screen.id == show.screen_id).first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Screen not found")

    db_show = models.Show(movie_id=show.movie_id, screen_id=show.screen_id, price=show.price, timing=show.timing)
    db.add(db_show)
    db.commit()
    db.refresh(db_show)
    return db_show


