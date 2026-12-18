from config import RAINFALL_EFFECTIVENESS
from fuzzy.irrigation_engine import IrrigationEngine
from ml.ann_predict import ANNPredictor
from services.water_calculation import water_volume_litres
from services.comparison_service import compare_water
class PredictionService:
 def __init__(self,predictor=None,fuzzy=None): self.predictor=predictor or ANNPredictor(); self.fuzzy=fuzzy or IrrigationEngine()
 def predict(self,values):
  etc=self.predictor.predict(values['eto'],values['crop'],values['growth_stage']); etc=min(etc,12.0)
  urgency=self.fuzzy.infer(etc,values['soil_moisture'],values['rainfall'],values['crop']); effective=float(values['rainfall'])*RAINFALL_EFFECTIVENESS
  net_demand=max(etc-effective,0); depth=max(net_demand*urgency/100,0); volume=water_volume_litres(depth,values['field_area']); comp=compare_water(values['field_area'],values['growth_stage'],depth)
  category='None' if urgency<12 else 'Low' if urgency<35 else 'Medium' if urgency<60 else 'High'
  return {'predicted_etc':etc,'fuzzy_urgency':urgency,'irrigation_category':category,'irrigation_depth':depth,'water_volume':volume,**comp}

