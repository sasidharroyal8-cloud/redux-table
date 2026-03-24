from sqlalchemy.orm import Session
import models
from auth import hash_password

def get_users(db: Session):
    return db.query(models.User).all()

def create_user(db: Session, user):
    db_user = models.User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        password=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email):
    return db.query(models.User).filter(models.User.email == email).first()

def delete_user(db: Session, user_id):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    db.delete(user)
    db.commit()

def update_user(db: Session, user_id, user):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()

    if db_user:
        db_user.name = user.name
        db_user.email = user.email
        db_user.phone = user.phone
        db.commit()
        db.refresh(db_user)

    return db_user