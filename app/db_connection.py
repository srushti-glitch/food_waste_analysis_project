from sqlalchemy import create_engine

engine = create_engine(
    "mysql+pymysql://fooduser:food123@127.0.0.1:3306/food_waste_db",
    pool_pre_ping=True
)

