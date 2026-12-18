"""Generate a reproducible, explicitly synthetic demonstration dataset."""
import csv, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
COEFFICIENTS = {
 "Tomato": {"Initial": .60, "Development": 1.00, "Mid-season": 1.15, "Late-season": .80},
 "Rice": {"Initial": 1.05, "Development": 1.15, "Mid-season": 1.20, "Late-season": .90},
 "Wheat": {"Initial": .70, "Development": 1.05, "Mid-season": 1.15, "Late-season": .40},
 "Maize": {"Initial": .30, "Development": .80, "Mid-season": 1.20, "Late-season": .60},
}
CROPS, STAGES = list(COEFFICIENTS), ["Initial", "Development", "Mid-season", "Late-season"]
FIELDS = ["crop","growth_stage","eto","soil_moisture","temperature","humidity","rainfall","kc","water_requirement"]
def generate_dataset(n=6000, seed=42, output=None):
    rng=random.Random(seed); rows=[]
    for _ in range(n):
        crop=rng.choice(CROPS); stage=rng.choice(STAGES); eto=rng.uniform(1,8); kc=COEFFICIENTS[crop][stage]
        rows.append({"crop":crop,"growth_stage":stage,"eto":round(eto,3),"soil_moisture":round(rng.uniform(0,100),2),"temperature":round(rng.uniform(10,45),2),"humidity":round(rng.uniform(10,100),2),"rainfall":round(rng.uniform(0,30),2),"kc":kc,"water_requirement":round(kc*eto,5)})
    out=Path(output) if output else ROOT/"data/processed/irrigation_dataset.csv"; out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    coeff=ROOT/"data/crop_coefficients.csv"; coeff.parent.mkdir(parents=True,exist_ok=True)
    with coeff.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(["crop","growth_stage","kc","status"])
        for c,stages in COEFFICIENTS.items():
            for s,k in stages.items(): w.writerow([c,s,k,"initial reference assumption; validate locally"])
    return rows
if __name__ == "__main__":
    rows=generate_dataset(); print(f"Generated {len(rows)} synthetic records -> data/processed/irrigation_dataset.csv")

