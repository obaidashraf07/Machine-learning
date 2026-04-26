import pandas as pd
import numpy as np

try:
    df = pd.read_csv("data.csv")
    print("Dataset loaded")
except:
    np.random.seed(1)

    data = {
        "Age": np.random.randint(18,60,50),
        "Salary": np.random.randint(30000,90000,50),
        "Experience": np.random.randint(0,20,50),
        "Department": np.random.choice(["IT","HR","Sales","Finance"],50),
        "City": np.random.choice(["Lahore","Karachi","Islamabad"],50)
    }

    df = pd.DataFrame(data)

    df.loc[5,"Salary"] = np.nan
    df.loc[10,"Experience"] = np.nan

    df.to_csv("data.csv",index=False)

print(df.head())

print(df.shape)

print(df.columns)

print(df.info())

print(df.describe())

print(df.isnull().sum())

if df["Salary"].isnull().sum() > 0:
    df["Salary"].fillna(df["Salary"].mean(), inplace=True)

if df["Experience"].isnull().sum() > 0:
    df["Experience"].fillna(df["Experience"].median(), inplace=True)

print(df.isnull().sum())

df = df.drop_duplicates()

print(df.groupby("Department")["Salary"].mean())

print(df["City"].value_counts())

df["Age_Group"] = pd.cut(df["Age"],bins=[0,25,40,60],
labels=["Young","Adult","Senior"])

df.to_csv("clean_data.csv",index=False)

print(df.head(10))