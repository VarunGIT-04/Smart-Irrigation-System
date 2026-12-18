import pytest
from services.water_calculation import water_volume_litres
from services.comparison_service import compare_water
from fuzzy.irrigation_engine import IrrigationEngine

def test_water_conversion(): assert water_volume_litres(2,10)==20
def test_zero_baseline():
 x=compare_water(10,'Initial',0,baseline_depth=0); assert x['water_saved_percent']==0
def test_fuzzy_range():
 e=IrrigationEngine(); assert 0<=e.infer(5,20,0)<=100
def test_fuzzy_rain_high_moisture():
 e=IrrigationEngine(); assert e.infer(8,90,20)<30
def test_bad_water_inputs():
 with pytest.raises(ValueError): water_volume_litres(-1,4)

