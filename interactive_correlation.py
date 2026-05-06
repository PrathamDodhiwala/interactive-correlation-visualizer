# interactive_correlation.py
import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Interactive Correlation Visualizer", layout="wide")

st.title("📊 Interactive Correlation Visualizer")

# Step 1: Upload CSV
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Data Preview:")
    st.dataframe(df.head())

    # Step 2: Select numerical columns
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if len(numeric_cols) < 2:
        st.warning("Your dataset needs at least 2 numerical columns for correlation.")
    else:
        st.sidebar.header("Settings")
        x_col = st.sidebar.selectbox("Select X-axis", numeric_cols, index=0)
        y_col = st.sidebar.selectbox("Select Y-axis", numeric_cols, index=1)
        corr_method = st.sidebar.selectbox(
            "Correlation Method", ["pearson", "spearman", "kendall"]
        )

        # Step 3: Show correlation matrix
        st.subheader("Correlation Matrix")
        corr_matrix = df[numeric_cols].corr(method=corr_method)
        fig_matrix = px.imshow(
            corr_matrix, text_auto=True, color_continuous_scale="Viridis"
        )
        st.plotly_chart(fig_matrix, use_container_width=True)

        # Step 4: Scatter plot with regression line
        st.subheader(f"Scatter Plot: {x_col} vs {y_col}")
        fig_scatter = px.scatter(
            df, x=x_col, y=y_col, trendline="ols", color_discrete_sequence=["#636EFA"]
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

        # Step 5: Pairplot
        if st.checkbox("Show Pairplot for numerical columns"):
            st.subheader("Pairplot")
            fig_pair = sns.pairplot(df[numeric_cols])
            st.pyplot(fig_pair)
