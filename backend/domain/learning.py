from functools import lru_cache
from hashlib import sha256
import json
from math import ceil
from random import Random

import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

RACKS = ((0, 'rack-a'), (1, 'rack-b'))

def historic():
    rng = Random(1095)
    for _ in range(360):
        grams = rng.randint(80,1200)
        moisture = rng.uniform(4,20)
        rack,scent = rng.randint(0,1),rng.randint(0,1)
        loss = grams*(0.03+.011*moisture+.012*rack+.018*scent)
        loss += max(0.0,moisture-13)*2.2+rng.uniform(-4,4)
        yield grams,moisture,rack,scent,max(0.0,loss)

@lru_cache(maxsize=1)
def trained():
    records = np.asarray(list(historic()))
    train,check = records[:280],records[280:]
    model = HistGradientBoostingRegressor(max_iter=120,max_bins=48,max_leaf_nodes=15,
        min_samples_leaf=9,l2_regularization=0.1,early_stopping=False,random_state=1095).fit(train[:,:4],train[:,4])
    return records,train,check,model

def underestimate_quantile(check, model):
    """同干燥架留出样本里，实际损耗高出预测损耗的部分取 90 分位。"""
    gap = check[:,4]-model.predict(check[:,:4])
    by_rack = {name: round(float(np.percentile(gap[check[:,2]==index],90)),3) for index,name in RACKS}
    samples = {name: int((check[:,2]==index).sum()) for index,name in RACKS}
    return {'by_rack':by_rack,'overall':round(float(np.percentile(gap,90)),3),'samples':samples}

def holdout_underestimation():
    _,_,check,model = trained()
    return underestimate_quantile(check,model)

def calculate(data):
    records,train,check,model = trained()
    estimated = float(model.predict([[data['target'],data['moisture'],int(data['dryer']=='rack-b'),int(data['scent']=='PAPER')]])[0])
    loss = round(max(0.0,estimated),3)
    risk = underestimate_quantile(check,model)
    return {'algorithm':'HistGradientBoostingRegressor','training':len(train),'holdout':len(check),
            'trees':model.n_iter_,'seed':1095,'loss_g':loss,'need_g':data['target']+ceil(max(0.0,estimated)),
            'underestimate_q90_g':risk['by_rack'],'underestimate_samples':risk['samples'],
            'manual_baseline_mae_g':round(mean_absolute_error(check[:,4],.15*check[:,0]),3),
            'holdout_mae_g':round(mean_absolute_error(check[:,4],model.predict(check[:,:4])),3),
            'input_hash':sha256(json.dumps([data,records.tolist()],sort_keys=True).encode()).hexdigest()}
