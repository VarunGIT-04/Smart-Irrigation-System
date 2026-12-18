from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
SECRET_KEY = "local-demo-change-before-deployment"
DATABASE_PATH = BASE_DIR / "data" / "irrigation_history.db"
RAINFALL_EFFECTIVENESS = 0.8
APPLICATION_EFFICIENCY = 1.0
BASELINE_MM_BY_STAGE = {"Initial": 4.0, "Development": 5.0, "Mid-season": 6.0, "Late-season": 4.0}
CROPS = ["Tomato", "Rice", "Wheat", "Maize"]
STAGES = ["Initial", "Development", "Mid-season", "Late-season"]
