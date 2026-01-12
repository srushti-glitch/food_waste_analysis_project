import pandas as pd
from sqlalchemy import create_engine

# MySQL connection
engine = create_engine(
    "mysql+pymysql://fooduser:food123@localhost:3306/food_waste_db"
)


df = pd.read_csv("data/food_waste.csv")


df.to_sql("food_waste", engine, if_exists="replace", index=False)

print("✅ successfull")
