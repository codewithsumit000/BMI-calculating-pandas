import pandas as pd


#  inserting the data into csv file class h/w.csv
# data ={
#     'name':['sumit','suman','sugog','shyam','ram'],
#     'height':[164,170,123,166,175],
#     'weight':[70,85,30,60,98]
# }

# df=pd.DataFrame(data)

# df.to_csv("height_weight.csv",index=False)

df = pd.read_csv(r"c:\Users\ACER\Desktop\machine learning\pandas\height_weight.csv")




df['Bmi']=df['weight']/((df['height']/100)**2)
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

df["Category"] = df["Bmi"].apply(bmi_category)


df.to_csv("bmi_result1.csv",index=False)

