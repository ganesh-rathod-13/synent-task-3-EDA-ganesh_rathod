import pandas as pd

df = pd.read_csv("Titanic-Dataset.csv")

print(df.shape)
print(df.isnull().sum())

df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
df = df.drop(columns=['Cabin'])

df = df.drop_duplicates()

df['Survived'] = df['Survived'].astype('category')
df['Pclass'] = df['Pclass'].astype('category')
df['Sex'] = df['Sex'].astype('category')
df['Embarked'] = df['Embarked'].astype('category')

df.columns = df.columns.str.lower()
df = df.rename(columns={'pclass': 'passenger_class'})

df.to_csv('titanic_cleaned.csv', index=False)
print(df.shape)