from flask import Blueprint,render_template,request,redirect,url_for,flash
from config import CROPS,STAGES
from services.prediction_service import PredictionService
from database.db import get_history,save_simulation
bp=Blueprint('main',__name__)
@bp.get('/')
def dashboard():
 rows=get_history(limit=500); latest=rows[0] if rows else None
 return render_template('dashboard.html',rows=rows,latest=latest,crops=CROPS)
@bp.route('/simulator',methods=['GET','POST'])
def simulator():
 if request.method=='GET': return render_template('simulator.html',crops=CROPS,stages=STAGES,form={})
 try:
  v={'crop':request.form['crop'],'growth_stage':request.form['growth_stage']}
  if v['crop'] not in CROPS or v['growth_stage'] not in STAGES: raise ValueError('Choose a supported crop and growth stage.')
  bounds={'eto':(1,8),'soil_moisture':(0,100),'temperature':(10,45),'humidity':(10,100),'rainfall':(0,30),'field_area':(.01,1e7)}
  for k,(lo,hi) in bounds.items():
   x=float(request.form[k]);
   if not lo<=x<=hi: raise ValueError(f'{k.replace("_"," ").title()} must be between {lo} and {hi}.')
   v[k]=x
  result=PredictionService().predict(v); save_simulation(v,result); return render_template('results.html',v=v,r=result)
 except Exception as exc:
  flash(str(exc),'danger'); return render_template('simulator.html',crops=CROPS,stages=STAGES,form=request.form),400
@bp.get('/history')
def history(): return render_template('history.html',rows=get_history(crop=request.args.get('crop') or None),crops=CROPS)
@bp.get('/about')
def about(): return render_template('about.html')
