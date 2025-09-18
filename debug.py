import pandas as pd

column_names = ['age', 'workclass', 'fnlwgt', 'education', 'education-num', 
               'marital-status', 'occupation', 'relationship', 'race', 'sex', 
               'capital-gain', 'capital-loss', 'hours-per-week', 'native-country', 'salary']
df = pd.read_csv('adult.data.csv', names=column_names)

print("Erste 5 Zeilen:")
print(df.head())
print("\nUnique Education Werte:")
print(df['education'].unique())
print("\nUnique Salary Werte:")  
print(df['salary'].unique())
print("\nAnzahl Bachelors:")
print((df['education'] == 'Bachelors').sum())
print("\nAnzahl >50K:")
print((df['salary'] == '>50K').sum())