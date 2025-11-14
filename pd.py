import pandas as pd
di={"name":["priyanshu","annkit"],
    "roll_no":[1,2],
    "branch":["aiml","etce"]}
s1=pd.DataFrame(di,[1,2])
s1.to_csv("mydata.csv")
print(s1)
