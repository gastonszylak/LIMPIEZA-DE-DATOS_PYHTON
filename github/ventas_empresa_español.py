import pandas as pd
import numpy as np

df=pd.read_csv("ventas_empresa_espanol.csv",encoding='utf-8-sig')
print(df.info())
print(df.head(3))

df["Monto_Cobrado"] = df["Monto_Cobrado"].astype(str).str.replace(r'[\$\.]', '', regex=True)
df["Monto_Cobrado"] = pd.to_numeric (df["Monto_Cobrado"], errors ="coerce")

df["fecha"] = pd.to_datetime(df["Fecha"], errors="coerce")

promedio = df["Monto_Cobrado"].mean()
df["Monto_Cobrado"] = df["Monto_Cobrado"].fillna(promedio)

print("\n---DATOS LIMPIOS Y LISTOS---")
print(df)
print("\n---TIPOS DE DATOS---")
print(df.dtypes)


# ¿Cuánto dinero total entró a la empresa?
print("Total ganado: ", df['Monto_Cobrado'].sum())

# ¿Qué empleado hizo más ventas?
print(df.groupby('Empleado')['Monto_Cobrado'].sum())
