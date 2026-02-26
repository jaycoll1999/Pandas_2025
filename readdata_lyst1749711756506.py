import pandas
df=pandas.read_csv('mydata.csv')
#print(df)
result=df.fillna(0)
print(result)