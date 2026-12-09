from pydantic import BaseModel

class TransactionCreate(BaseModel):
    id:str
    transaction_type: str
    amount:float
    description: str | None = None

class TransactionResponse(BaseModel):
    id:str
    transaction_type:str
    amount:float
    description:str | None = None

    model_config = {"from_attributes":True}