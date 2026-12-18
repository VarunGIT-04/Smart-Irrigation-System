from config import BASELINE_MM_BY_STAGE, APPLICATION_EFFICIENCY
def compare_water(area,stage,proposed_depth,efficiency=APPLICATION_EFFICIENCY,baseline_depth=None):
    baseline_mm=BASELINE_MM_BY_STAGE[stage] if baseline_depth is None else float(baseline_depth)
    baseline=baseline_mm*float(area)
    proposed=float(proposed_depth)/float(efficiency)*float(area)
    saved=baseline-proposed
    return {'baseline_water':baseline,'proposed_water':proposed,'water_saved':saved,'water_saved_percent':(saved/baseline*100 if baseline else 0.0)}
