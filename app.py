import streamlit as st
from src.parser import parse_apple_health_xml
from src.processor import clean_and_aggregate
from src.visualizer import plot_all
import pandas as pd

st.set_page_config(page_title="HealthVista: Apple Health Dashboard", layout="wide")
st.title("🏥 HealthVista: Apple Health Dashboard")
st.write("Upload your exported Apple Health XML file to view your health trends.")

uploaded_file = st.file_uploader("Choose your Apple Health export XML file", type=["xml"])

if uploaded_file is not None:
    with st.spinner("Parsing Apple Health data..."):
        try:
            df = parse_apple_health_xml(uploaded_file)
            if not df.empty:
                st.success("File parsed successfully!")
                st.write("Preview (first 50 rows):")
                st.dataframe(df.head(50), use_container_width=True)
                metrics = clean_and_aggregate(df)
                plot_all(metrics)
            else:
                st.error("No records found in the XML file.")
        except Exception as e:
            st.error(f"Could not parse file: {e}")
else:
    st.info("Please upload your Apple Health XML file to begin.")
