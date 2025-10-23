import pandas as pd
import numpy as np

data={
    "CUSTOMERS":["Divya","Vidhi","Varun","Sahil","Khushi","Sunny","Mayank","Purvi","Nikil","Sakshi"],
    "REVIEWS":["Satisfied","Neutral","Very Unsatisfied","Very Satisfied","Neutral","Unsatisfied","Neutral","Satisfied","Very Satisfied","Very Satisfied"]
}
output=pd.DataFrame(data)

Satisfaction_order=["Very Unsatisfied","Unsatisfied","Neutral","Satisfied","Very Satisfied"]
mapping={level:rank for rank, level in enumerate(Satisfaction_order, start=1)}
print(mapping)

output["Satisfaction_Ordinal"] = output["REVIEWS"].map(mapping)
print("ORDINAL CODING")
print(output)