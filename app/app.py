import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud


# Load Data

@st.cache_data
@st.cache_data
def load_data():
    if os.path.exists("../notebooks/data/metadata.csv"):
        df = pd.read_csv("../notebooks/data/metadata.csv", nrows=5000, low_memory=False)
    else:
        st.warning("⚠️ Full metadata.csv not found. Loading sample instead.")
        df = pd.read_csv("../notebooks/data/metadata_sample.csv")
    return df

df = load_data()


# Streamlit App Layout

st.title("📊 CORD-19 Research Explorer")
st.write("An interactive app to explore the COVID-19 research dataset (CORD-19 metadata).")

# Year filter
years = df["year"].dropna().unique()
years = sorted([int(y) for y in years if pd.notnull(y)])
year_range = st.slider("Select Year Range:", min(years), max(years), (2020, 2021))
filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.write(f"Showing results for **{len(filtered_df):,} papers** published between {year_range[0]} and {year_range[1]}.")


# Visualization 1: Publications over time

st.subheader("📈 Publications Over Time")
pub_counts = filtered_df["year"].value_counts().sort_index()

fig, ax = plt.subplots()
sns.barplot(x=pub_counts.index, y=pub_counts.values, ax=ax, color="skyblue")
ax.set_title("Number of Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Visualization 2: Top Journals

st.subheader("🏛️ Top Publishing Journals")
top_journals = filtered_df["journal"].value_counts().head(10)

fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax, color="lightgreen")
ax.set_title("Top 10 Journals")
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)


# Visualization 3: Word Cloud of Titles

st.subheader("☁️ Word Cloud of Paper Titles")
text = " ".join(filtered_df["title"].dropna().astype(str))
wc = WordCloud(width=800, height=400, background_color="white").generate(text)

fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wc, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)


# Data Preview

st.subheader("📑 Sample Data")
st.dataframe(filtered_df[["title", "authors", "journal", "year"]].head(10))
