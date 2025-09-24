from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    contact = Column(String)
    summary = Column(String)
    experiences = Column(String)
    education = Column(String)
    skills = Column(String)

    user_id = Column(Integer, ForeignKey("user.id"))

    user = relationship("User", backref="profile")
