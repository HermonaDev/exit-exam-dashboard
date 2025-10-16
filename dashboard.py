import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Ethiopian Exit Exam Dashboard", layout="wide")

# --- Sidebar Navigation ---
tab = st.sidebar.radio(
    "Go to",
    [
        "Home",
        "Overview",
        "Department Analysis",
        "Score Distribution",
        "Top Performers",
        "Raw Data"
    ]
)

# --- Load Data ---
df = pd.read_csv('results.csv')
df['Numeric Score'] = (
    df['Score']
    .astype(str)
    .str.replace('%', '')
    .replace({'N/A': np.nan, 'NG': np.nan, 'NA': np.nan, '': np.nan})
    .pipe(pd.to_numeric, errors='coerce')
)
departments = sorted([
    d for d in df['Department'].dropna().unique()
    if isinstance(d, str) and d != "N/A"
])

# --- HOME PAGE ---
if tab == "Home":
    st.markdown("<h1 style='text-align:center; color:#1252a6;'>Ethiopian Exit Exam Results Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>This is the dashboard for ASTU's exit exam result.</h3>", unsafe_allow_html=True)
    #st.image("https://upload.wikimedia.org/wikipedia/commons/1/12/Ethiopia_Flag_Map.svg", caption='Ethiopia National Exam Analysis', use_column_width=True)
    st.markdown("---")
    st.info("Use the sidebar to analyze and visualize data.")

# --- OVERVIEW ---
if tab == "Overview":
    st.title("Overview")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Students", len(df))
    col2.metric("Departments", len(departments))
    col3.metric("Max Score", f"{df['Numeric Score'].max():.1f}")
    col4.metric("Min Score", f"{df['Numeric Score'].min():.1f}")
    st.markdown("### Students per Department")
    dept_counts = df['Department'].value_counts().reset_index()
    dept_counts.columns = ['Department', 'Count']
    st.plotly_chart(
        px.bar(dept_counts, x='Department', y='Count', title="Number of Students per Department"),
        use_container_width=True
    )

# --- DEPARTMENT ANALYSIS ---
if tab == "Department Analysis":
    st.title("Department Analysis")
    department = st.sidebar.selectbox("Select department", departments)
    filtered_df = df[df['Department'] == department].copy()
    st.write(f"**Total Students in {department}:** {len(filtered_df)}")
    st.write(
        f"**Mean:** {filtered_df['Numeric Score'].mean():.2f} | "
        f"Median:** {filtered_df['Numeric Score'].median():.2f} | "
        f"Max:** {filtered_df['Numeric Score'].max():.2f} | "
        f"Min:** {filtered_df['Numeric Score'].min():.2f}"
    )
    st.dataframe(filtered_df)
    st.download_button(
        "Download filtered results as CSV",
        filtered_df.to_csv(index=False),
        "filtered_results.csv",
        "text/csv"
    )
    st.markdown("#### Score Distribution in Department")
    hist = px.histogram(filtered_df, x='Numeric Score', nbins=20, title=f"Score Histogram: {department}")
    st.plotly_chart(hist, use_container_width=True)

# --- SCORE DISTRIBUTION ---
if tab == "Score Distribution":
    st.title("Score Distribution")
    sel_dept = st.selectbox("Department", ["All"] + departments)
    if sel_dept == "All":
        df_view = df
    else:
        df_view = df[df['Department'] == sel_dept]
    st.plotly_chart(
        px.histogram(df_view, x='Numeric Score', color='Department' if sel_dept == "All" else None,
                     nbins=25, title="Score Histogram"),
        use_container_width=True
    )
    st.plotly_chart(
        px.box(df_view, x="Department", y="Numeric Score", points="all",
               title="Score Boxplot by Department") if sel_dept == "All"
        else px.box(df_view, y="Numeric Score", points="all", title=f"Score Boxplot: {sel_dept}"),
        use_container_width=True
    )

# --- TOP PERFORMERS ---
if tab == "Top Performers":
    st.title("Top Performers")
    sel_dept = st.selectbox("Select department for ranking", ["All"] + departments)
    n_students = st.slider("Number of top students to display", 5, 50, 10)
    if sel_dept == "All":
        top = df.sort_values("Numeric Score", ascending=False).head(n_students)
    else:
        top = df[df['Department'] == sel_dept].sort_values("Numeric Score", ascending=False).head(n_students)
    st.subheader(f"Top {n_students} Students {'Overall' if sel_dept == 'All' else sel_dept}")
    st.table(top[['Full Name', 'Username', 'Department', 'Score']])

# --- RAW DATA ---
if tab == "Raw Data":
    st.title("Raw Data Viewer")
    st.dataframe(df)
    st.download_button(
        "Download Entire Results (CSV)",
        df.to_csv(index=False),
        "all_results.csv",
        "text/csv"
    )
