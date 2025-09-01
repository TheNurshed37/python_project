import pandas as pd
from sqlalchemy import create_engine

# File path to your CSV
df = pd.read_csv("/home/nurshed/Desktop/python/work/fastApi_project/s_dataset.csv")

# Connect to PostgreSQL
engine = create_engine("postgresql://postgres:abcd1234@localhost:5432/studentsApplication")

# Insert data into Postgres
# This will replace the table if it exists
df.to_sql('students', engine, if_exists='replace', index=False)

print("Dataset inserted into Postgres successfully!")
