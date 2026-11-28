from sqlalchemy import Boolean, CheckConstraint, Column, DateTime, Float, ForeignKey, Integer, String, Table

from core.db import metadata


weighings = Table('weighings', metadata,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('code', String(64), nullable=False, unique=True),
    Column('order_ref', String(64), ForeignKey('scent_orders.code'), nullable=False),
    Column('dry_g', Float, nullable=False),
    Column('short_g', Float, nullable=False),
    Column('late', Boolean, nullable=False),
    Column('weighed_at', DateTime, nullable=False),
    CheckConstraint('dry_g >= 0'),
    CheckConstraint('short_g >= 0'),
)
