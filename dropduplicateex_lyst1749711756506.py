import pandas

data={
    "name":["Sachin","Rahul","Vishal","Sourav","Sachin"],
    "department":["IT","Comp","IT","Comp","IT"],
    "salary":[10000, 25000, 35000, 45000,10000]
}

df=pandas.DataFrame(data)
print(df.dtypes)
#print(df)
# dd=df.drop_duplicates()
# print(dd)