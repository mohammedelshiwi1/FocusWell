import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
import xgboost as xgb
from sklearn.metrics import mean_squared_error,r2_score,mean_absolute_error

df=pd.read_csv("tpad.csv")

df=df.drop(columns=['ID','Name','Location'])

df=df[df['Gender']!='Other']

df=df.drop(columns='School_Grade')

gender_encoder=LabelEncoder()
df['Gender']=gender_encoder.fit_transform(df['Gender'])

encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
ct = ColumnTransformer(
    transformers=[('encoder', encoder,['Phone_Usage_Purpose'] )],
    remainder='passthrough'
)

x=df.drop(columns=['Addiction_Level'])
y=df['Addiction_Level']

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)

x_train=ct.fit_transform(x_train)
x_test=ct.transform(x_test)

model=xgb.XGBRegressor()

model.fit(x_train,y_train)

y_pred=model.predict(x_test)

print("MSE:", mean_squared_error(y_test,y_pred))
print("MAE:", mean_absolute_error(y_test,y_pred))
print("R2:", r2_score(y_test,y_pred))

# Save the model and encoders
import joblib
joblib.dump(model, 'addiction_model.pkl')
joblib.dump(ct, 'column_transformer.pkl')
joblib.dump(gender_encoder, 'gender_encoder.pkl')