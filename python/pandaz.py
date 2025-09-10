import pandas as pd
#create a dataframe for 3 dictionares
data = {
  'name':['mukami'],
  'age':[25],
  'city':['abuja']
}
df = pd.DataFrame(data)#create a dataframe from dictionary
print("DataFrame created from dictionary:")
print(df)#print dataframe

#average age
average_age = df['Age'].mean #calculate average age
print(f"\n")


df['Country']




df.to_csv
