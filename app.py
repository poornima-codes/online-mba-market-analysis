import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Online MBA Market Analysis", page_icon="📊", layout="wide")
st.title("Online MBA Market & Competitor Analysis")
st.write("Compare program fees, specialisations, duration and eligibility across a sample dataset.")
df = pd.read_csv("universities.csv")
st.warning("Sample records are illustrative, not verified current university offers. Confirm all details from official university sources.")
with st.sidebar:
    specs = st.multiselect("Specialisation", sorted(df["Specialisation"].unique()), default=sorted(df["Specialisation"].unique()))
    modes = st.multiselect("Learning mode", sorted(df["Learning Mode"].unique()), default=sorted(df["Learning Mode"].unique()))
    max_fee = st.slider("Maximum fee (₹)", int(df["Total Fee (INR)"].min()), int(df["Total Fee (INR)"].max()), int(df["Total Fee (INR)"].max()), step=5000)
f = df[df["Specialisation"].isin(specs) & df["Learning Mode"].isin(modes) & (df["Total Fee (INR)"] <= max_fee)]
a,b,c = st.columns(3)
a.metric("Programs compared", len(f))
b.metric("Average fee", f"₹{f['Total Fee (INR)'].mean():,.0f}" if len(f) else "—")
c.metric("Lowest fee", f"₹{f['Total Fee (INR)'].min():,.0f}" if len(f) else "—")
st.subheader("Program comparison")
st.dataframe(f.sort_values("Total Fee (INR)"), use_container_width=True, hide_index=True)
if len(f):
    st.subheader("Fee comparison")
    st.plotly_chart(px.bar(f, x="University", y="Total Fee (INR)", color="Specialisation", hover_data=["Duration (Years)", "Eligibility"]), use_container_width=True)
    st.subheader("Fee vs duration")
    st.plotly_chart(px.scatter(f, x="Duration (Years)", y="Total Fee (INR)", color="Learning Mode", hover_name="University"), use_container_width=True)
st.subheader("Research checklist")
st.markdown("- Verify total fees and additional examination charges.\n- Check accreditation and admission eligibility.\n- Record the official source URL and date checked for every program.")
st.download_button("Download comparison CSV", f.to_csv(index=False).encode(), "mba_comparison.csv", "text/csv")
