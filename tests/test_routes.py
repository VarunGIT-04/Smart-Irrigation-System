from app import create_app

def test_pages():
    c=create_app({'TESTING':True}).test_client()
    for path in ['/','/simulator','/history','/about']:
        assert c.get(path).status_code==200

def test_invalid_input_is_rejected_before_inference():
    c=create_app({'TESTING':True}).test_client()
    response=c.post('/simulator',data={'crop':'Tomato','growth_stage':'Initial','eto':'80','soil_moisture':'50','temperature':'25','humidity':'50','rainfall':'0','field_area':'10'})
    assert response.status_code==400
