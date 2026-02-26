import pandas

data={
    "name":["Sachin","Rahul","Vishal","Sourav"],
    "department":["IT","Comp","IT","Comp"],
    "salary":[10000, 25000, 35000, 45000]
}

df=pandas.DataFrame(data)
# print(df)
selecteddata=df.filter(items=['name','salary'])
#print(selecteddata)
# conditiondata=df[(df['salary']>25000) & (df['department']=="IT")]
# print(conditiondata)
sorteddata=df.sort_values(by='name')
print(sorteddata)