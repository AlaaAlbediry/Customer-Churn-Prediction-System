import pandas as pd
import numpy as np

# generate data for 1000 customer

np.random.seed(42)
data= {
    'CustomerID': range(1001, 2001),
    'Age': np.random.randint(18,70,size=1000),
    'Tenure_Months':np.random.randint(1,72,size=1000),
    'Monthly_Charges':np.round(np.random.uniform(20,120,size=1000),2),
    'Total_Charges':np.round(np.random.uniform(100 , 5000, size=1000), 2),
    'Dependent':np.random.choice(['Yes','No'],size=1000),
    'Churn':np.random.choice([1,0], size=1000 , p=[0.3 ,0.7])

}


df= pd.DataFrame(data)
df.to_csv('customer_data.csv', index=False)
print("تم إنشاء ملف البيانات customer_data.csv بنجاح!")