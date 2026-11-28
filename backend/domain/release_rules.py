from core.records import need
from domain.learning import holdout_underestimation


def minimum_g(order):
    """订单约定的最低干重；早期未单列的订单以目标干料克数作为约定值。"""
    return float(order['minimum_g'] if order['minimum_g'] is not None else order['grams'])


def rack_risk(dryer):
    """同干燥架留出样本中，实际损耗高出预测损耗部分的 90 分位。"""
    risk = holdout_underestimation()
    need(dryer in risk['by_rack'], '订单干燥架不在留出样本分组内，无法推算免称')
    return risk['by_rack'][dryer], risk['samples'][dryer]


def exemption(card, order, sheet):
    """足重免称：实领克数 - 预测损耗 - 同架留出低估 90 分位。"""
    quantile, samples = rack_risk(order['dryer'])
    issued = float(card['issued_g'] if card['issued_g'] is not None else card['grams'])
    loss = float(sheet['loss_g'])
    minimum = minimum_g(order)
    projected = issued - loss - quantile
    return {
        'rule': '实领克数-预测损耗-同架留出低估90分位>=约定最低干重',
        'issued_g': issued,
        'loss_g': loss,
        'holdout_underestimate_q90_g': quantile,
        'holdout_samples': samples,
        'projected_dry_g': round(projected, 3),
        'minimum_g': minimum,
        'eligible': projected >= minimum,
    }
