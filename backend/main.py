from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, crud
from auth import verify_password, create_token
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "API Running"}

# 🔐 LOGIN
@app.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, user.email)

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_token({"user_id": db_user.id})

    return {"access_token": token}

# 📊 CRUD APIs

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return crud.get_users(db)

@app.post("/users")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.put("/users/{id}")
def update_user(id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.update_user(db, id, user)

@app.delete("/users/{id}")
def delete_user(id: int, db: Session = Depends(get_db)):
    crud.delete_user(db, id)
    return {"message": "Deleted"}