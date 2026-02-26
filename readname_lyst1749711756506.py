import pandas

data={
    "firstname":["Jay ","Rohan ","Ravi "],
    "lastname":["Verma","Sharma","Kumar"]
}
df=pandas.DataFrame(data)
#print(df)
# df['fullname']=df['firstname']+df['lastname']
# print(df)
df=df.rename(columns={'firstname':'fname','lastname':'lname'})
print(df)