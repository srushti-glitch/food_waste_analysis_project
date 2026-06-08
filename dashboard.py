import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Food Waste Analytics Dashboard",
    page_icon="🍽️",
    layout="wide"
)

# ------------------ DB CONNECTION ------------------
from sqlalchemy import text

username = "fooduser"
password = quote_plus("food123")
database = "food_waste_db"

engine = create_engine(
    f"mysql+mysqlconnector://{username}:{password}@localhost/{database}",
    pool_pre_ping=True
)

@st.cache_data
def load_data():
    with engine.connect() as connection:
        df = pd.read_sql(text("SELECT * FROM food_waste"), connection)
    return df

df = load_data()

# ------------------ TITLE ------------------
st.title("🍽️ Food Waste Analytics Dashboard")
st.markdown("### Data-driven insights to reduce food wastage")

# ------------------ KPI METRICS ------------------
total_waste = df["quantity_kg"].sum()
top_city = df.groupby("city")["quantity_kg"].sum().idxmax()
top_food = df.groupby("food_type")["quantity_kg"].sum().idxmax()
top_day = df.groupby("day_of_week")["quantity_kg"].sum().idxmax()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Waste (kg)", f"{total_waste:.1f}")
col2.metric("Most Wasteful City", top_city)
col3.metric("Most Wasted Food", top_food)
col4.metric("Peak Waste Day", top_day)

st.divider()

# ------------------ FOOD TYPE ANALYSIS ------------------
st.subheader("🥗 Waste by Food Type")

food_grp = df.groupby("food_type", as_index=False)["quantity_kg"].sum()

col1, col2 = st.columns(2)
col1.plotly_chart(
    px.bar(food_grp, x="food_type", y="quantity_kg", title="Food Waste by Type"),
    use_container_width=True
)

col2.plotly_chart(
    px.pie(food_grp, names="food_type", values="quantity_kg", hole=0.4,
           title="Food Waste Share"),
    use_container_width=True
)

st.divider()

# ------------------ CITY ANALYSIS ------------------
st.subheader("🏙️ Waste by City")

city_grp = df.groupby("city", as_index=False)["quantity_kg"].sum()

col1, col2 = st.columns(2)
col1.plotly_chart(
    px.bar(city_grp, x="quantity_kg", y="city", orientation="h",
           title="City-wise Food Waste"),
    use_container_width=True
)

heatmap_data = df.pivot_table(
    values="quantity_kg",
    index="city",
    columns="food_type",
    aggfunc="sum"
).fillna(0)

col2.plotly_chart(
    px.imshow(heatmap_data, title="City vs Food Type Heatmap"),
    use_container_width=True
)

st.divider()

# ------------------ TIME OF DAY ANALYSIS ------------------
st.subheader("⏰ Waste by Time of Day")

time_grp = df.groupby("time_of_day", as_index=False)["quantity_kg"].sum()

col1, col2 = st.columns(2)
col1.plotly_chart(
    px.line(time_grp, x="time_of_day", y="quantity_kg",
            title="Waste Trend by Time of Day"),
    use_container_width=True
)

col2.plotly_chart(
    px.area(time_grp, x="time_of_day", y="quantity_kg",
            title="Waste Density by Time"),
    use_container_width=True
)

st.divider()

# ------------------ DAY OF WEEK ANALYSIS ------------------
st.subheader("📅 Waste by Day of Week")

day_grp = df.groupby("day_of_week", as_index=False)["quantity_kg"].sum()

col1, col2 = st.columns(2)
col1.plotly_chart(
    px.bar(day_grp, x="day_of_week", y="quantity_kg",
           title="Weekly Waste Pattern"),
    use_container_width=True
)

col2.plotly_chart(
    px.box(df, x="day_of_week", y="quantity_kg",
           title="Waste Distribution per Day"),
    use_container_width=True
)

st.divider()

# ------------------ CORRELATION ------------------
st.subheader("📊 Correlation Analysis")

numeric_df = df.select_dtypes(include="number")
st.plotly_chart(
    px.imshow(numeric_df.corr(), text_auto=True, title="Correlation Heatmap"),
    use_container_width=True
)

st.divider()

