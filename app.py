import streamlit as st
import pandas as pd
from relational_algebra import selection_greater_than
from io import StringIO

st.set_page_config(page_title="Events >100 Participants", layout="centered")

st.title("Relational Algebra — Events with > 100 participants")
st.markdown("This demo shows the relational algebra selection that returns events with more than 100 participants.")

st.sidebar.header("Data source")
use_sample = st.sidebar.checkbox("Use sample data (bundled)", value=True)
uploaded_file = st.sidebar.file_uploader("Or upload events CSV", type=["csv"]) 

if use_sample and uploaded_file is None:
    df = pd.read_csv("data/sample_events.csv")
elif uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Failed to read CSV: {e}")
        st.stop()
else:
    st.info("No data chosen — please select sample data or upload a CSV.")
    st.stop()

st.subheader("Input data (first 10 rows)")
st.dataframe(df.head(10))

numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
if not numeric_cols:
    st.error("No numeric column found in data to use as 'participants'. Add a numeric 'participants' column.")
    st.stop()

participants_col = st.selectbox("Select participants column", numeric_cols, index=0)
threshold = st.number_input("Threshold (participants > )", min_value=0, value=100)

st.markdown("---")
st.subheader("Relational algebra expression")
ra_expr = f"σ_{{{participants_col} > {int(threshold)}}}(Events)"
st.code(ra_expr)

st.subheader("SQL Equivalent")
sql = f"SELECT * FROM Events WHERE {participants_col} > {int(threshold)};"
st.code(sql)

result = selection_greater_than(df, participants_col, threshold)

st.subheader(f"Result — events with {participants_col} > {int(threshold)}")
st.write(f"{len(result)} rows returned")
st.dataframe(result)

csv_buf = StringIO()
result.to_csv(csv_buf, index=False)
csv_bytes = csv_buf.getvalue().encode('utf-8')

st.download_button("Download results as CSV", data=csv_bytes, file_name=f"events_gt_{int(threshold)}.csv")

st.markdown("---")
st.header("Notes & Next steps")
st.markdown("""
- This demo implements a simple **selection** operator from relational algebra. 
- Extend with projection (π), selection with multiple predicates (AND/OR), joins, aggregation, and set operations.
- To deploy: push the repo to GitHub and connect it to Streamlit Cloud or run locally with `streamlit run app.py`.
""")