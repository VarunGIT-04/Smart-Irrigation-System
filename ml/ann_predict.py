"""Validated prediction wrapper for the saved Keras model."""
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
class ANNPredictor:
 def __init__(self, model_path=None, encoder_path=None):
  import joblib, tensorflow as tf
  self.model=tf.keras.models.load_model(model_path or ROOT/'models/ann_model.keras')
  self.encoder=joblib.load(encoder_path or ROOT/'models/encoders.pkl')
 def predict(self, eto, crop, growth_stage):
  if not np.isfinite(float(eto)) or not 1<=float(eto)<=8: raise ValueError('ETo must be between 1 and 8 mm/day.')
  import pandas as pd
  x=self.encoder.transform(pd.DataFrame([{'eto':float(eto),'crop':crop,'growth_stage':growth_stage}])).astype('float32')
  y=float(self.model.predict(x,verbose=0)[0,0])
  if not np.isfinite(y) or y<0: raise ValueError('ANN returned an invalid ETc prediction.')
  return y
