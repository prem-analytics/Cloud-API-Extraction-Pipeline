import streamlit as st
import duckdb
import pandas as pd
import extract_api
import transform_api

st.set_page_config(page_title="Cloud API Extraction Pipeline", layout="wide")

st.title("📡 Cloud API Extraction & Analytics Pipeline")
st.markdown("Automating remote REST API orchestration, string parsing, and target account classification modeling inside an analytical warehouse.")

db_filename = "cloud_analytics.db"

# --- PRODUCTION LAYER ORCHESTRATION CHECK ---
db_conn = duckdb.connect(db_filename)
try:
    tables = [row[0] for row in db_conn.execute("SHOW TABLES").fetchall()]
except Exception:
    tables = []

if "fct_corporate_user_marts" not in tables:
    with st.spinner("⏳ First-time cloud setup: Triggering API handshake and executing SQL parsing marts..."):
        extract_api.fetch_and_stage_api_data()
        transform_api.transform_staged_api_data()
    st.success("✅ Remote account profiles successfully staged and modeled!")

# Pull the modeled data mart
df_marts = db_conn.execute("SELECT * FROM fct_corporate_user_marts").df()
db_conn.close()

# --- METRICS OVERVIEW ---
total_profiles = len(df_marts)
enterprise_count = len(df_marts[df_marts['account_tier_classification'] == 'Enterprise Target'])
unique_domains = df_marts['email_domain'].nunique()

st.subheader("📋 Core Account Mart Statistics")
m_col1, m_col2, m_col3 = st.columns(3)
with m_col1:
    st.metric(label="Total Ingested Profiles", value=total_profiles)
with m_col2:
    st.metric(label="High-Value Enterprise Targets", value=enterprise_count)
with m_col3:
    st.metric(label="Unique Corporate Domains Mapped", value=unique_domains)

st.markdown("---")

# --- VISUALIZATION SECTION ---
v_col1, v_col2 = st.columns(2)

with v_col1:
    st.markdown("**Account Tier Classification Matrix**")
    tier_chart = df_marts.groupby('account_tier_classification').size().reset_index(name='count')
    st.bar_chart(data=tier_chart, x='account_tier_classification', y='count', color='#4B90FF')

with v_col2:
    st.markdown("**Corporate Reach: Tracked Domains Preview**")
    st.dataframe(df_marts[['full_name', 'email_domain', 'website']], use_container_width=True, hide_index=True)

st.subheader("🗄️ Downstream Production Warehouse Mart View (`fct_corporate_user_marts`)")
st.dataframe(df_marts, use_container_width=True)