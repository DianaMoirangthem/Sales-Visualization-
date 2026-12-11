
import streamlit as st

st.set_page_config(page_title="Streamlit Test", layout="wide")

st.title("Sales Dashboard Test")
st.success("Streamlit is working successfully!")

st.write("If you can see this message, the application is rendering correctly.")

st.metric("Total Sales", "42.90M")
st.metric("Total Profit", "4.28M")
