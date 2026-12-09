from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base
from sqlalchemy import String, Boolean

class Transactions(Base):
    __tablename__ = "transactions"
    id:Mapped[int] = mapped_column(primary_key=True, index=True)
    transaction_type:Mapped[str] = mapped_column(str(500), nullable=False)
    description:Mapped[str | None] = mapped_column(String(500), nullable=True)
    amount:Mapped[float] = mapped_column(nullable=False)