from app.database.db import Base

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, DateTime, Uuid, Integer, Numeric, ForeignKey, LargeBinary
from sqlalchemy.sql import text

from uuid import UUID
from datetime import datetime

class ReceiptImage(Base):
    __tablename__="receipt_images"

    id: Mapped[UUID] = mapped_column(Uuid,
                                     primary_key=True,
                                     server_default=text("gen_random_uuid()"))
    receipt_image: Mapped[bytes] = mapped_column(LargeBinary,
                                    nullable=False)

class Expense(Base):
    __tablename__="expenses"

    id: Mapped[UUID] = mapped_column(Uuid,
                                     primary_key=True,
                                     server_default=text("gen_random_uuid()"))
    receipt_id: Mapped[UUID] = mapped_column(Uuid,
                                             ForeignKey("receipts.id"),
                                             nullable=False) 
    item_name: Mapped[str] = mapped_column(String,
                                           nullable=False)
    category: Mapped[str] = mapped_column(String,
                                          nullable=False,
                                          comment="where the item should be grouped up")
    quantity: Mapped[int] = mapped_column(Integer,
                                          comment="number of items bought for that specific object")
    item_price: Mapped[float] = mapped_column(Numeric,
                                              nullable=False,
                                              comment="the price of the item")
    
class Receipts(Base):
    __tablename__="receipts"

    id: Mapped[UUID] = mapped_column(Uuid,
                                     primary_key=True,
                                     server_default=text("gen_random_uuid()"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),
                                    nullable=False,
                                    server_default=text("now()"))
    purchase_date: Mapped[datetime] = mapped_column(DateTime,
                                                    nullable=False,
                                    comment="The time date when the purchase was made")
    store_name: Mapped[str] = mapped_column(String,
                                            nullable=False)
    total: Mapped[float] = mapped_column(Numeric,
                                         nullable=False,
                                         comment="the total price of the receipt")
    image_path: Mapped[str] = mapped_column(String,
                                            nullable=False,
                                            comment= "the directory where the image has been stored")
    