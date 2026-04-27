# Import libraries
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for visuals
sns.set(style="whitegrid")

# Load dataset
df = pd.read_csv("customer_data.csv")

# Title
st.title("Customer Behavior Dashboard")

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("Filters")

# Gender filter (if exists)
if 'Gender' in df.columns:
    gender = st.sidebar.selectbox("Select Gender", ["All"] + list(df['Gender'].unique()))
    if gender != "All":
        df = df[df['Gender'] == gender]

# -----------------------------
# Show Data
# -----------------------------
st.subheader("Dataset Preview")
st.dataframe(df.head())

# -----------------------------
# 1. Histogram (Numerical)
# -----------------------------
if 'Purchase Amount (USD)' in df.columns:
    st.subheader("Purchase Amount Distribution")

    fig, ax = plt.subplots()
    sns.histplot(df['Purchase Amount (USD)'], bins=20, kde=True, ax=ax)

    ax.set_title("Distribution of Purchase Amounts")
    st.pyplot(fig)

# -----------------------------
# 2. All Items Purchased (Bar Chart)
# -----------------------------
if 'Item purchased' in df.columns:
    st.subheader("All Items Purchased")

    # Count all item purchases
    item_counts = df['Item purchased'].value_counts()

    # Create figure (wider to fit labels)
    fig, ax = plt.subplots(figsize=(14,6))

    # Plot bar chart
    sns.barplot(x=item_counts.index, y=item_counts.values, ax=ax)

    # Rotate labels so they don't overlap
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')

    # Labels and title
    ax.set_xlabel("Item")
    ax.set_ylabel("Count")
    ax.set_title("Count of All Items Purchased")

    # Prevent labels from getting cut off
    plt.tight_layout()

    # Display in Streamlit
    st.pyplot(fig)

# -----------------------------
# 3. Items by Season (Grouped Bar)
# -----------------------------
if 'Item Purchased' in df.columns and 'Season' in df.columns:
    st.subheader("Top Items by Season")

    top_items = df['Item Purchased'].value_counts().nlargest(5).index
    filtered_df = df[df['Item Purchased'].isin(top_items)]

    fig, ax = plt.subplots(figsize=(8,6))
    sns.countplot(
        data=filtered_df,
        y='Item Purchased',
        hue='Season',
        ax=ax
    )

    ax.set_title("Top Items by Season")
    st.pyplot(fig)

# -----------------------------
# 4. Boxplot (Spending vs Gender)
# -----------------------------
if 'Purchase Amount (USD)' in df.columns and 'Gender' in df.columns:
    st.subheader("Purchase Amount by Gender")

    fig, ax = plt.subplots()
    sns.boxplot(x='Gender', y='Purchase Amount (USD)', data=df, ax=ax)

    ax.set_title("Purchase Amount Comparison")
    st.pyplot(fig)

# -----------------------------
# 5. Heatmap (Item vs Gender)
# -----------------------------
if 'Item Purchased' in df.columns and 'Gender' in df.columns:
    st.subheader("Heatmap: Item Purchases by Gender")

    ct = pd.crosstab(df['Item Purchased'], df['Gender'])

    # Limit to top 10 items
    ct = ct.loc[ct.sum(axis=1).nlargest(10).index]

    fig, ax = plt.subplots(figsize=(8,6))
    sns.heatmap(ct, annot=True, fmt="d", cmap="coolwarm", ax=ax)

    ax.set_title("Purchase Patterns by Gender")

    st.pyplot(fig)

# -----------------------------
# Insights Section
# -----------------------------
st.subheader("Key Insights")

st.write("""
- The dashboard highlights the most frequently purchased items.
- Gender-based differences reveal potential customer preferences.
- Spending behavior varies across demographic groups.
- These insights can help guide targeted marketing strategies.
""")