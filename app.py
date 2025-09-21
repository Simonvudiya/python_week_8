import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Can the virus be transmitted asymptomatically or during the incubation period_.csv")

# Title
st.title("COVID-19 Research Data Explorer")

# Show first rows
st.subheader("Dataset Preview")
st.write(df.head())

# Sidebar filters
st.sidebar.header("Filters")
column = st.sidebar.selectbox("Select a column to explore", df.columns)

# Show missing values
st.subheader("Missing Values")
st.write(df.isnull().sum())

# Plot selected column
st.subheader(f"Distribution of {column}")
fig, ax = plt.subplots()
sns.countplot(x=column, data=df, ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)
