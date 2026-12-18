from database.db import init_db,save_simulation,get_history

def test_history_round_trip(tmp_path):
    p=tmp_path/'history.db'; init_db(p)
    v={'crop':'Tomato','growth_stage':'Initial','eto':3,'soil_moisture':20,'temperature':27,'humidity':50,'rainfall':0,'field_area':25}
    r={'predicted_etc':1.8,'fuzzy_urgency':60,'irrigation_category':'High','irrigation_depth':1.08,'water_volume':27,'baseline_water':100,'proposed_water':27,'water_saved':73}
    save_simulation(v,r,p); rows=get_history(path=p)
    assert len(rows)==1 and rows[0]['crop']=='Tomato' and rows[0]['water_volume']==27
