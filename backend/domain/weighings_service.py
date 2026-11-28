from datetime import datetime, timezone

from sqlalchemy import select

from core.records import find, get, insert, need, update
from domain.deliveries_model import deliveries
from domain.release_rules import minimum_g
from domain.scent_orders_model import scent_orders
from domain.weighings_model import weighings


def scan_weighings(conn):
    return [dict(row) for row in conn.execute(select(weighings).order_by(weighings.c.code)).mappings()]


def record_weighing(conn, user, data):
    order = get(conn, scent_orders, data.order_ref, lock=True)
    need(order['state'] in {'已核销', '已交货'}, '订单尚未扣料核销，不能登记实称')
    need(data.dry_g >= 0, '实称干重不能为负')
    existing = find(conn, weighings, lock=True, code=data.code)
    if existing is not None:
        need(existing['order_ref'] == order['code'] and abs(existing['dry_g'] - float(data.dry_g)) < 1e-9,
             '称重编号已用于其他订单或干重，不能改写')
        # 同一笔称重重试：返回原记录，不重复累计欠交。
        return existing
    # 与交货并发时按入账先后判定：此处已持有订单行锁，能读到先入账的交货。
    delivery = find(conn, deliveries, lock=True, order_ref=order['code'])
    late = delivery is not None
    short = max(0.0, minimum_g(order) - float(data.dry_g)) if late else 0.0
    entry = insert(conn, weighings, code=data.code, order_ref=order['code'], dry_g=float(data.dry_g),
                   short_g=short, late=late, weighed_at=datetime.now(timezone.utc))
    if short > 0:
        # 放行依据快照保持交货当时原样；欠交克数单独累计在交货记录上。
        update(conn, deliveries, delivery['code'], short_g=delivery['short_g'] + short)
    return entry
