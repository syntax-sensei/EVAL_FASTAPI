from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from database import Base
from sqlalchemy.orm import relationship

class Theater(Base):
    __tablename__ = "theaters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    
    # Relationships can be defined here if needed
    screens = relationship("Screen", back_populates="theater")

class Screen(Base):
    __tablename__ = "screens"

    id = Column(Integer, primary_key=True, index=True)
    theater_id = Column(Integer, ForeignKey("theaters.id"))
    name = Column(String, index=True)
    
    # Relationships can be defined here if needed
    seats = relationship("Seat", back_populates="screen")
    shows = relationship("Show", back_populates="screen")
    theater = relationship("Theater", back_populates="screens")

class Seat(Base):
    __tablename__ = "seats"

    id = Column(Integer, primary_key=True, index=True)
    screen_id = Column(Integer, ForeignKey("screens.id"))
    seat_number = Column(String, index=True)
    
    # Relationships can be defined here if needed
    screen = relationship("Screen", back_populates="seats")
    bookings = relationship("Booking", secondary="booking_seats", back_populates="seats")
    

class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    desc = Column(String, index=True)
    duration = Column(Integer)
    
    # Relationships can be defined here if needed
    shows = relationship("Show", back_populates="movie")

class Show(Base):
    __tablename__ = "shows"

    id = Column(Integer, primary_key=True, index=True)
    movie_id = Column(Integer, ForeignKey("movies.id"))
    screen_id = Column(Integer, ForeignKey("screens.id"))
    price = Column(Float)
    timing = Column(DateTime, index=True)

    # Relationships can be defined here if needed

    movie = relationship("Movie", back_populates="shows")
    screen = relationship("Screen", back_populates="shows")
    bookings = relationship("Booking", back_populates="show")

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String, index=True)
    user_email = Column(String, index=True)
    booking_date = Column(DateTime, index=True)
    total_price = Column(Float)
    show_id = Column(Integer, ForeignKey("shows.id"))

    # Relationships can be defined here if needed
    show = relationship("Show", back_populates="bookings")
    seats = relationship("Seat", secondary="booking_seats", back_populates="bookings")




