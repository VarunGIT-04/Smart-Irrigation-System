from fuzzy.irrigation_engine import IrrigationEngine

def test_supported_scenarios():
    engine=IrrigationEngine()
    for etc,soil,rain in [(5,20,0),(8,90,20),(3,40,4),(7,15,0)]:
        value=engine.infer(etc,soil,rain)
        assert 0<=value<=100

def test_high_moisture_heavy_rain_reduces_urgency():
    assert IrrigationEngine().infer(8,90,20)<30
