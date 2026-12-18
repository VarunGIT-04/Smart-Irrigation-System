import sqlite3
from config import DATABASE_PATH

def connect(path=DATABASE_PATH):
 path.parent.mkdir(parents=True,exist_ok=True); db=sqlite3.connect(path); db.row_factory=sqlite3.Row; return db
def init_db(path=DATABASE_PATH):
 schema=(path.parent.parent/'database/schema.sql').read_text(encoding='utf-8') if path==DATABASE_PATH else (DATABASE_PATH.parent.parent/'database/schema.sql').read_text(encoding='utf-8')
 with connect(path) as db: db.executescript(schema)
def save_simulation(values,result,path=DATABASE_PATH):
 init_db(path); keys=['crop','growth_stage','eto','soil_moisture','temperature','humidity','rainfall','field_area','predicted_etc','fuzzy_urgency','irrigation_category','irrigation_depth','water_volume','baseline_water','proposed_water','water_saved']; data={**values,**result}
 with connect(path) as db:
  cur=db.execute('INSERT INTO simulation_history ('+','.join(keys)+') VALUES ('+','.join('?' for _ in keys)+')',[data[k] for k in keys]); return cur.lastrowid
def get_history(crop=None,limit=100,path=DATABASE_PATH):
 init_db(path); sql='SELECT * FROM simulation_history'; args=[]
 if crop: sql+=' WHERE crop=?'; args.append(crop)
 sql+=' ORDER BY timestamp DESC,id DESC LIMIT ?'; args.append(limit)
 with connect(path) as db: return [dict(x) for x in db.execute(sql,args).fetchall()]
