from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nom = Column(String, nullable=False)
    email = Column(String, unique=True, index=True)
    actif = Column(Boolean, default=True)

    captures = relationship("Capture", back_populates="owner")


class Capture(Base):
    __tablename__ = "captures"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    label = Column(String, nullable=False)
    score = Column(Float, nullable=False)
    time = Column(String)
    location = Column(String, default="")
    inference_time = Column(Integer, default=0)

    owner = relationship("User", back_populates="captures")
