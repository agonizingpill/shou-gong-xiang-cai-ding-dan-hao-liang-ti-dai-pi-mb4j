from datetime import datetime, timezone

from sqlalchemy import select

from core.records import find, get, insert, need, update
from domain.blend_cards_model import blend_cards
from domain.deliveries_model import deliveries
from domain.loss_sheets_model import loss_sheets
from domain.release_rules import exemption, minimum_g
from domain.scent_orders_model import scent_orders
from domain.weighings_model import weighings


def deliver(conn, user, data):
    card = get(conn, blend_cards, data.card, lock=True)
    order = get(conn, scent_orders, card['order_ref'], lock=True)
    existing = find(conn, deliveries, lock=True, order_ref=order['code'])
    if existing is not None:
        need(existing['code'] == data.code and existing['card'] == card['code'],
             '该订单已交货，不能重复放行')
        return existing
    need(card['state'] == '已核销', '制单尚未扣料核销，不能交货')
    need(order['state'] == '已核销', '订单已变更，请核对制单凭证')
    minimum = minimum_g(order)
    # 交货前实称优先于免称推算。订单行锁已保证与称重入账互斥，锁定读再取最新已提交记录，
    # 因此两者并发时按入账先后判定：先入账的称重参与放行，后入账的另记欠交。
    weighing = conn.execute(select(weighings).where(weighings.c.order_ref == order['code'])
                            .order_by(weighings.c.weighed_at.desc(), weighings.c.code.desc())
                            .with_for_update()).mappings().first()
    if weighing is not None:
        need(float(weighing['dry_g']) >= minimum,
             f'交货前实称 {weighing["dry_g"]:g} g 低于约定最低干重 {minimum:g} g，不能放行')
        basis = '实称放行'
        released = float(weighing['dry_g'])
        evidence = {'rule': '交货前实称干重>=约定最低干重', 'weighing': weighing['code'],
                    'dry_g': released, 'minimum_g': minimum, 'evaluated_at': _now()}
    else:
        sheet = get(conn, loss_sheets, card['sheet'])
        estimate = exemption(card, order, sheet)
        need(estimate['eligible'],
             f'免称推算干重 {estimate["projected_dry_g"]:g} g 低于约定最低干重 {minimum:g} g，需实称后交货')
        basis = '免称放行'
        released = estimate['projected_dry_g']
        evidence = estimate | {'evaluated_at': _now()}
    entry = insert(conn, deliveries, code=data.code, order_ref=order['code'], card=card['code'],
                   basis=basis, released_g=released, minimum_g=minimum, evidence=evidence, short_g=0.0)
    update(conn, scent_orders, order['code'], state='已交货')
    return entry


def _now():
    return datetime.now(timezone.utc).isoformat()
