import pandas as pd
import numpy as np

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Zaid", "Ayesha"],
    "Age": [20, 21, 19, 22, 20],
    "Study_Hours": [2, 5, 3, 8, 6],
    "Marks": [45, 80, 55, 95, 85],
}

df = pd.DataFrame(data)

print(df)

df.head()       # First 5 rows
df.tail()       # Last 5 rows
df.shape        # Number of rows and columns
df.columns      # Column names
df.info()       # Data types and missing values
df.describe()   # Statistical summary
df[""].value_counts() #tell the occurance of object
df.isnull().sum() #check the sum of null values in dataframe
df["Age"].unique #give the array of unique elements


#selecting columns
df["Marks"]

#select multiple columns
df[["Name", "Marks"]]

#select rows using iloc
df.iloc[0]       # First row
df.iloc[0:3]     # First three rows

#filtering data
df[df["Marks"] > 80]

#multiple conditions
df[(df["Marks"] > 70) & (df["Age"] < 22)]

#creating and modifying
df["Passed"] = df["Marks"] >= 40
df["Marks_Doubled"] = df["Marks"] * 2

#updating values
df.loc[df["Name"] == "Ali", "Marks"] = 60

#deleting columns
df.drop(columns=["Marks_Doubled"], inplace=True)

#missing values
df.isnull().sum()

#removing rows which contains null values
df.dropna()

#fill missing values
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())


"""Excercize
1. Create a column Performance that contains "Good" if marks are at least 75, otherwise "Needs Improvement".
2. Find students whose marks are between 50 and 90 (inclusive).
3. Calculate the average study hours of students who scored above 70.
"""

df["Performance"]=np.where(df["Marks"]>=75, "Good", "Need Improvement" ) #np.where(condition, value_if_true, value_if_false)

df[(df["Marks"]>=50) & (df["Marks"]<=90)]

print(df["Marks"])
print(df[df["Marks"]>50])

#creating dataframe

data=np.arange(0,20).reshape(5,4)

df=pd.DataFrame(data=data, index=["Row1", "Row2", "Row3", "Row4", "Row5"], columns=["Col1", "Col2", "Col3", "Col4"])
print(df, df.head())
