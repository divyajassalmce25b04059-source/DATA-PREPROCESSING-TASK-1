import pandas as pd
import numpy as np

data={
    "FOOD":["Margherita","Dosa Idli","Rajma Chawal","Tofu","Fettuccine Alfredo","Dim Sum","Dal Makhni","Chowmein","Spaghetti","Spring Roll"],
    "CUISINE":["Italian","Indian","Indian","Chinese","Italian","Chinese","Indian","Chinese","Italian","Chinese"]
}
output=pd.DataFrame(data)
cuisine_type= output["CUISINE"].unique()
for CUISINE in cuisine_type:
    output[CUISINE] = np.where(output['CUISINE'] == CUISINE, 1, 0)
    
print(output)
    