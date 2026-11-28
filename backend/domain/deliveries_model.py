from sqlalchemy import CheckConstraint, Column, Float, ForeignKey, JSON, String, Table

from core.db import metadata


deliveries = Table('deliveries', metadata,
    Column('code', String(64), primary_key=True),
    Column('order_ref', String(64), ForeignKey('scent_orders.code'), nullable=False, unique=True),
    Column('card', String(64), ForeignKey('blend_cards.code'), nullable=False),
    Column('basis', String(64), nullable=False),
    Column('released_g', Float, nullable=False),
    Column('minimum_g', Float, nullable=False),
    Column('evidence', JSON, nullable=False),
    Column('short_g', Float, nullable=False),
    CheckConstraint("basis in ('免称放行','实称放行')"),
    CheckConstraint('released_g >= 0'),
    CheckConstraint('minimum_g >= 0'),
    CheckConstraint('short_g >= 0'),
)
