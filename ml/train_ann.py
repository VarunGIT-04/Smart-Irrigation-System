"""Train and save the TensorFlow/Keras MLP."""
import json, random
from pathlib import Path
import numpy as np, pandas as pd, joblib, tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from ml.data_preprocessing import generate_dataset
ROOT=Path(__file__).resolve().parents[1]
def train():
    random.seed(42); np.random.seed(42); tf.random.set_seed(42)
    data=ROOT/'data/processed/irrigation_dataset.csv'
    df=pd.read_csv(data) if data.exists() else generate_dataset()
    X=df[['eto','crop','growth_stage']]; y=df['water_requirement'].to_numpy(dtype='float32')
    pre=ColumnTransformer([('categories',OneHotEncoder(handle_unknown='ignore',sparse_output=False),['crop','growth_stage']),('eto',StandardScaler(),['eto'])])
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
    a=pre.fit_transform(Xtr).astype('float32'); b=pre.transform(Xte).astype('float32')
    model=tf.keras.Sequential([tf.keras.layers.Input((a.shape[1],)),tf.keras.layers.Dense(32,activation='relu'),tf.keras.layers.Dense(16,activation='relu'),tf.keras.layers.Dense(1,activation='linear')])
    model.compile(optimizer='adam',loss='mse',metrics=['mae'])
    model.fit(a,ytr,validation_split=.15,epochs=100,batch_size=32,verbose=0,callbacks=[tf.keras.callbacks.EarlyStopping(patience=8,restore_best_weights=True)])
    pred=model.predict(b,verbose=0).ravel(); modeldir=ROOT/'models'; modeldir.mkdir(exist_ok=True); model.save(modeldir/'ann_model.keras'); joblib.dump(pre,modeldir/'encoders.pkl')
    metrics={'mae':float(mean_absolute_error(yte,pred)),'rmse':float(np.sqrt(mean_squared_error(yte,pred))),'r2':float(r2_score(yte,pred)),'test_rows':int(len(yte))}
    (modeldir/'evaluation.json').write_text(json.dumps(metrics,indent=2)); (modeldir/'model_metadata.json').write_text(json.dumps({'features':['eto','crop','growth_stage'],'target':'water_requirement (ETc mm/day)','seed':42,'synthetic_data':True,'metrics':metrics},indent=2)); print(json.dumps(metrics,indent=2)); return metrics
if __name__=='__main__': train()
