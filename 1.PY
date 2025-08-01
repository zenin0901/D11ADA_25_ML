
import numpy as np

import pandas as pd

df = pd.read_csv("Ecommerce.csv")

print(df)

df.head()

df[df['Customer_rating']>3]

df.describe()

df['Salary'] = [50000, 60000, 70000]

df.loc[:2, 'Salary'] = [50000, 60000, 70000]



df.head()

df.head(3)

data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35]
}
dff = pd.DataFrame(data)

print(dff)

df.drop('Salary', axis=1)


df.isnull().sum()


np.zeros((2, 3))

np.random.rand(2, 2)


df = np.read_csv(".csv")

xd = np.mean(df['Discount_offered'])

print(xd)
data = {
    'ID': [1, 2, 3, 4, 5],
    'Warehouse_block': ['D', 'F', 'A', 'B', 'C'],
    'Mode_of_Shipment': ['Flight'] * 5,
    'Customer_care_calls': [4, 4, 2, 3, 2],
    'Customer_rating': [2, 5, 2, 3, 2],
    'Cost_of_the_Product': [177, 216, 183, 176, 184],
    'Prior_purchases': [3, 2, 4, 4, 3],
    'Product_importance': ['low', 'low', 'low', 'medium', 'medium'],
    'Gender': ['F', 'M', 'M', 'M', 'F'],
    'Discount_offered': [44, 59, 48, 10, 46],
    'Weight_in_gms': [1233, 3088, 3374, 1177, 2484],
    'Reached.on.Time_Y.N': [1, 1, 1, 1, 1],
    'Salary': [50000.0, 60000.0, 70000.0, np.nan, np.nan]
}

df = pd.DataFrame(data)


df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

df = df.drop('ID', axis=1)

label_cols = ['Warehouse_block', 'Mode_of_Shipment', 'Product_importance', 'Gender']
le = LabelEncoder()

for col in label_cols:
    df[col] = le.fit_transform(df[col])


