from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base

db = create_engine('sqlite:///banco.db')

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column("id", Integer, nullable=False, primary_key=True, autoincrement=True)
    name = Column("name", String)
    email = Column("email", String,  nullable=False)
    password = Column("password", String)
    active = Column("active", Boolean)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, name, email, password, active=True, admin=False):
        self.name = name
        self.email = email
        self.password = password
        self.active = active
        self.admin = admin

class Order(Base):
    __tablename__ = 'orders'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String)
    user = Column("user", Integer, ForeignKey('users.id'))
    price = Column("price", Float)

    def __init__(self, user_id, status="PENDING", price=0):
        self.user_id = user_id
        self.status = status
        self.price = price  

class ItemOrder(Base):
    __tablename__ = 'item_order'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    order_id = Column("order_id", Integer, ForeignKey('orders.id'))
    item_name = Column("item_name", String)
    quantity = Column("quantity", Integer)
    price = Column("price", Float)

    def __init__(self, order_id, item_name, quantity, price):
        self.order_id = order_id
        self.item_name = item_name
        self.quantity = quantity
        self.price = price