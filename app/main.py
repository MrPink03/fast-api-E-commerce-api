from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.models.transaction import Transactions
from app.schemas.transaction import TransactionCreate, TransactionResponse
from app.database import Base, engine, get_db
from app.models import transaction

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/")
def welcome():
    return {"message: welcome to finance tracker created by drPink"}

@app.get("/about")
def about():
    return {"message":"this app can track your income and expensess"}

@app.post("/transactions")
def create_transactions(transaction_data:TransactionCreate,  db:Session = Depends(get_db)):
    new_transaction = Transactions(transaction_type=transaction_data.transaction_type,
                                   description=transaction_data.description, amount=transaction_data.amount)

    db.add(new_transaction)
    db.commit()
    return new_transaction

@app.get("/transactions/all_transactions")
def get_transactions_all(db:Session = Depends(get_db)):
    get_transactions = db.query(transaction.Transactions).all()
    return get_transactions

@app.get("transactions/{transaction_id}")
def get_transacation(transaction_id:int, db:Session =  Depends(get_db)):
    get_transaction = db.query(transaction.Transactions).filter(transaction.Transactions.id == transaction_id).first()
    return get_transaction

@app.put("transaction/transaction_id")
def update_transaction(transaction_id:int, transaction_data: TransactionCreate, db:Session = Depends(get_db)):
    exisiting_transaction = db.query(transaction.Transactions).filter(transaction.Transactions.id == transaction_id).first()
    if exisiting_transaction is None:
        return{"message":"sorry transaction doesnt exisit!"}
    exisiting_transaction.amount = transaction_data.amount
    exisiting_transaction.description = transaction_data.description
    exisiting_transaction.transaction_type = transaction_data.transaction_type

    db.commit()
    db.refresh(exisiting_transaction)
    return exisiting_transaction

@app.delete("transactions/{transaction_id")
def delete_transaction(transaction_id:int, transaction_data:TransactionCreate, db:Session = Depends(get_db)):
    exisiting_transaction = db.query(transaction.Transactions).filter(transaction.Transactions.id == transaction_id).first()
    if exisiting_transaction is None:
        return "die all of you!"
    db.delete(exisiting_transaction)
    db.commit()
    return "transaction deleted!"