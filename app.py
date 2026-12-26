import streamlit as st
import pandas as pd
from pathlib import Path
import os
from dotenv import load_dotenv
from groq import Groq
# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Restaurant Analytics Assistant",
    page_icon="🍽️",
    layout="wide"
)
# --------------------------------
# INITIALIZE GROQ AI
# --------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if api_key:
    groq_client = Groq(api_key=api_key)
else:
    groq_client = None
    st.warning("Groq API key not found. AI Assistant is unavailable.")


# --------------------------------
# PROFESSIONAL DASHBOARD STYLING
# --------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    h1 {
        color: #183153;
        font-weight: 700;
    }

    h2, h3 {
        color: #24476b;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e1e7ef;
    }

    [data-testid="stSidebar"] {
        background-color: #eaf0f8;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------
# 2. DASHBOARD HEADER
# --------------------------------

st.title("🍽️ AI-Powered Restaurant Analytics Assistant")

st.write(
    "An interactive analytics dashboard to explore "
    "restaurant ratings, pricing, cuisines and customer engagement."
)

st.divider()

# --------------------------------
# 3. LOAD DATASET
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "outputs" / "cleaned_restaurant_data.csv"

try:
    df = pd.read_csv(DATA_PATH)
    st.success("Restaurant dataset loaded successfully!")

except FileNotFoundError:
    st.error("Cleaned dataset not found. Please check your outputs folder.")
    st.stop()

# --------------------------------
# 4. KPI CALCULATIONS
# --------------------------------

total_restaurants = df["Restaurant Name"].nunique()

average_rating = round(
    df["Aggregate rating"].mean(), 2
)

total_votes = df["Votes"].sum()

total_cities = df["City"].nunique()

# --------------------------------
# 5. DISPLAY KPI CARDS
# --------------------------------

st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Restaurants",
    f"{total_restaurants:,}"
)

col2.metric(
    "Average Rating",
    average_rating
)

col3.metric(
    "Total Customer Votes",
    f"{total_votes:,}"
)

col4.metric(
    "Cities Covered",
    total_cities
)

st.divider()

# --------------------------------
# 6. INTERACTIVE FILTERS
# --------------------------------

st.sidebar.header("Dashboard Filters")

# City filter
city_list = sorted(df["City"].dropna().unique())

selected_cities = st.sidebar.multiselect(
    "Select Cities",
    city_list,
    default=city_list
)

# Cuisine filter
cuisine_list = sorted(
    df["Cuisines"].dropna().unique()
)

selected_cuisines = st.sidebar.multiselect(
    "Select Cuisines",
    cuisine_list
)

# Apply filters
filtered_df = df[
    (df["City"].isin(selected_cities)) &
    (
        df["Cuisines"].isin(selected_cuisines)
        if selected_cuisines
        else True
    )
]

st.subheader("🔎 Filtered Restaurant Data")

st.write(
    f"Restaurants matching filters: {len(filtered_df):,}"
)

st.dataframe(filtered_df.head(20), use_container_width=True)

# --------------------------------
# 7. RESTAURANT ANALYTICS CHARTS
# --------------------------------

import matplotlib.pyplot as plt

st.divider()
st.header("📈 Restaurant Analytics")

# Chart 1: Rating Distribution
st.subheader("1. Restaurant Rating Distribution")

rating_counts = filtered_df["Rating text"].value_counts()

fig1, ax1 = plt.subplots(figsize=(9, 4))
rating_counts.plot(kind="bar", ax=ax1)

ax1.set_xlabel("Rating Category")
ax1.set_ylabel("Number of Restaurants")
ax1.set_title("Restaurant Rating Distribution")
plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig1)
plt.close(fig1)

# Chart 2: Price Range Analysis
st.subheader("2. Restaurant Distribution by Price Range")

price_counts = filtered_df["Price range"].value_counts().sort_index()

fig2, ax2 = plt.subplots(figsize=(9, 4))
price_counts.plot(kind="bar", ax=ax2)

ax2.set_xlabel("Price Range")
ax2.set_ylabel("Number of Restaurants")
ax2.set_title("Restaurants by Price Range")
plt.tight_layout()

st.pyplot(fig2)
plt.close(fig2)

# Chart 3: Online Delivery Analysis
st.subheader("3. Online Delivery Availability")

delivery_counts = filtered_df["Has Online delivery"].value_counts()

fig3, ax3 = plt.subplots(figsize=(6, 4))
delivery_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax3
)

ax3.set_ylabel("")
ax3.set_title("Online Delivery Availability")

st.pyplot(fig3)
plt.close(fig3)

# --------------------------------
# 8. CUSTOMER ENGAGEMENT ANALYSIS
# --------------------------------

st.divider()
st.header("🏆 Customer Engagement Analysis")

top_restaurants = (
    filtered_df.groupby("Restaurant Name")["Votes"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.subheader("Top 10 Restaurants by Customer Votes")

fig4, ax4 = plt.subplots(figsize=(11, 5))

top_restaurants.sort_values().plot(
    kind="barh",
    ax=ax4
)

ax4.set_xlabel("Total Customer Votes")
ax4.set_ylabel("Restaurant Name")
ax4.set_title("Most Popular Restaurants")

plt.tight_layout()

st.pyplot(fig4)
plt.close(fig4)

# Display restaurant ranking
st.subheader("Restaurant Popularity Ranking")

st.dataframe(
    top_restaurants.reset_index(),
    use_container_width=True
)

# --------------------------------
# 10. CITY-WISE PERFORMANCE
# --------------------------------

st.divider()
st.header("🌆 City-Wise Performance Analysis")

city_analysis = (
    filtered_df.groupby("City")
    .agg(
        Total_Restaurants=("Restaurant Name", "nunique"),
        Average_Rating=("Aggregate rating", "mean"),
        Total_Votes=("Votes", "sum")
    )
    .sort_values(
        by="Total_Restaurants",
        ascending=False
    )
    .head(10)
    .reset_index()
)

st.subheader("Top 10 Cities by Restaurant Count")

st.bar_chart(
    city_analysis.set_index("City")["Total_Restaurants"]
)

st.subheader("City Performance Table")

city_analysis["Average_Rating"] = (
    city_analysis["Average_Rating"].round(2)
)

st.dataframe(
    city_analysis,
    use_container_width=True
)

# --------------------------------
# 9. DOWNLOAD FILTERED DATA
# --------------------------------

st.divider()
st.header("📥 Download Your Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Restaurant Data",
    data=csv_data,
    file_name="filtered_restaurant_data.csv",
    mime="text/csv"
)

st.success(
    "You can download the restaurant records based on your selected filters."
)


st.caption("Restaurant Analytics Dashboard | Built with Python, Pandas and Streamlit")

# --------------------------------
# 11. AI RESTAURANT DATA ASSISTANT
# --------------------------------

st.divider()

st.header("🤖 AI Restaurant Data Assistant")

st.write(
    "Ask questions about your restaurant dataset "
    "and get AI-powered explanations."
)

# Prepare restaurant dataset context for AI

data_context = f"""
Restaurant Dataset Summary:

Total Restaurants: {df['Restaurant Name'].nunique()}
Total Cities: {df['City'].nunique()}
Average Restaurant Rating: {df['Aggregate rating'].mean():.2f}
Total Customer Votes: {df['Votes'].sum()}

Top 10 Cities by Restaurant Count:
{df['City'].value_counts().head(10).to_string()}

Top 10 Most Common Cuisines:
{df['Cuisines'].value_counts().head(10).to_string()}

Top 10 Restaurants by Votes:
{df.groupby('Restaurant Name')['Votes'].sum().nlargest(10).to_string()}

Average Rating by Price Range:
{df.groupby('Price range')['Aggregate rating'].mean().round(2).to_string()}
"""
if groq_client:

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    user_question = st.chat_input(
        "Ask something about your restaurant data..."
    )

    if user_question:

        st.session_state.messages.append({
            "role": "user",
            "content": user_question
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):

            with st.spinner("AI is analysing your question..."):

                try:
                    response = groq_client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {
     "role": "system",
    "content": f"""
    You are an expert Restaurant Data Analyst.

    Answer the user's questions using the following
    actual restaurant dataset statistics:

    {data_context}

    Instructions:
    1. Use the provided statistics to answer questions.
    2. Never invent numbers or facts.
    3. If the information is unavailable, say so.
    4. Explain findings in simple, professional language.
    5. Use bullet points when helpful.
    """
},
                            {
                                "role": "user",
                                "content": user_question
                            }
                        ]
                    )

                    answer = response.choices[0].message.content

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"AI Error: {e}")

else:
    st.warning("Please configure your Groq API key.")
