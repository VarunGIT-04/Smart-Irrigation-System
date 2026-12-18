from ml.data_preprocessing import generate_dataset
import csv
def test_dataset_generation(tmp_path):
 p=tmp_path/'rows.csv'; rows=generate_dataset(100,123,p)
 with p.open(encoding='utf-8') as f: data=list(csv.DictReader(f))
 assert len(rows)==100 and len(data)==100
 assert set(['crop','growth_stage','eto','water_requirement']).issubset(data[0])
 assert all(float(r['water_requirement'])>=0 for r in data)
