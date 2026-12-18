import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'models/evaluation.json'
if __name__=='__main__': print(json.dumps(json.loads(p.read_text()),indent=2) if p.exists() else 'Train the ANN first: python -m ml.train_ann')
