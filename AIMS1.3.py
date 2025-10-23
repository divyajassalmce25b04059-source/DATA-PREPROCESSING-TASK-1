import pandas as pd
import numpy as np

data={
    "NAME":["Divya","Yash","Teena","Vidhi","Pranav","Laksh","Mayank","Kritika","Aashi","Pari"],
    "age":[17,28,np.nan, 57,29,26,45,np.nan,37,23],
    "gender":["F","M","F",np.nan,"M","M","M","F","F",np.nan]
}
output=pd.DataFrame(data)


mean_age=output["age"].mean(skipna=True)
output["age_imputed"]= output["age"].fillna(mean_age)

mode_gender= output["gender"].mode()[0]
output["gender_imputed"]= output["gender"].fillna(mode_gender)

print(output)