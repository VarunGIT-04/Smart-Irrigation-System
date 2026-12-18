"""Universes and membership curves for the Mamdani system."""
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
from fuzzy.crop_profiles import CROP_PROFILES

def build_variables(crop='Tomato'):
    etc=ctrl.Antecedent(np.arange(0,12.1,.1),'etc')
    soil=ctrl.Antecedent(np.arange(0,101,1),'soil')
    rain=ctrl.Antecedent(np.arange(0,30.1,.1),'rain')
    urgency=ctrl.Consequent(np.arange(0,100.1,1),'urgency')
    etc['low']=fuzz.trapmf(etc.universe,[0,0,2,4]); etc['medium']=fuzz.trimf(etc.universe,[2,5.5,8]); etc['high']=fuzz.trapmf(etc.universe,[6,8,12,12])
    profile=CROP_PROFILES.get(crop,CROP_PROFILES['Tomato'])['soil_membership']
    soil['low']=fuzz.trapmf(soil.universe,profile['low']); soil['medium']=fuzz.trimf(soil.universe,profile['medium']); soil['high']=fuzz.trapmf(soil.universe,profile['high'])
    rain['none']=fuzz.trapmf(rain.universe,[0,0,.3,1]); rain['moderate']=fuzz.trimf(rain.universe,[.5,4,8]); rain['heavy']=fuzz.trapmf(rain.universe,[6,10,30,30])
    urgency['none']=fuzz.trapmf(urgency.universe,[0,0,5,12]); urgency['low']=fuzz.trimf(urgency.universe,[5,20,35]); urgency['medium']=fuzz.trimf(urgency.universe,[25,48,70]); urgency['high']=fuzz.trapmf(urgency.universe,[60,78,100,100])
    return etc,soil,rain,urgency
