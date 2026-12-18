from skfuzzy import control as ctrl
from fuzzy.membership_functions import build_variables
from fuzzy.fuzzy_rules import build_rules
class IrrigationEngine:
 def __init__(self): self.crop=None; self.variables=None; self.system=None
 def infer(self,etc,soil_moisture,rainfall,crop='Tomato'):
  if self.crop!=crop:
   self.crop=crop; self.variables=build_variables(crop); self.system=ctrl.ControlSystem(build_rules(self.variables))
  e,s,r=map(float,(etc,soil_moisture,rainfall))
  if not (0<=e<=12 and 0<=s<=100 and 0<=r<=30): raise ValueError('Fuzzy inputs outside supported ranges.')
  sim=ctrl.ControlSystemSimulation(self.system,flush_after_run=1); sim.input['etc']=e; sim.input['soil']=s; sim.input['rain']=r; sim.compute(); out=float(sim.output['urgency'])
  if not 0<=out<=100: raise ValueError('Fuzzy inference returned invalid urgency.')
  return out
