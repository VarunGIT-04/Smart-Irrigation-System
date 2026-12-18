import pytest
from services.water_calculation import water_volume_litres
from services.comparison_service import compare_water

def test_mm_area_to_litres(): assert water_volume_litres(2.5,100)==250

def test_invalid_water_inputs():
    with pytest.raises(ValueError): water_volume_litres(-1,10)
    with pytest.raises(ValueError): water_volume_litres(1,10,0)

def test_zero_baseline_is_safe():
    result=compare_water(10,'Initial',1,baseline_depth=0)
    assert result['water_saved']==-10 and result['water_saved_percent']==0
