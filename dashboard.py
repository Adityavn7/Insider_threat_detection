import pandas as pd
import streamlit as st
import plotly.express as px
import sqlite3

# Connect to DB and load logs
conn = sqlite3.connect("logs.db")
df = pd.read_sql("SELECT * FROM events", conn)

# Load anomalies (alerts)
try:
    anomalies = pd.read_csv("alerts.csv")
except:
    anomalies = pd.DataFrame(columns=['timestamp', 'user', 'ip', 'status'])

st.set_page_config(page_title="Insider Threat Dashboard", layout="wide")

st.title("🚨 Insider Threat Monitoring Dashboard")

# Sidebar filters
st.sidebar.header("Filters")
user_list = df['user'].unique().tolist()
selected_user = st.sidebar.selectbox("Select User", ["All Users"] + user_list)

if selected_user != "All Users":
    df = df[df['user'] == selected_user]
    anomalies = anomalies[anomalies['user'] == selected_user]

# Summary metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Logins", len(df))
col2.metric("Failed Logins", len(df[df['status'] == "failure"]))
col3.metric("Anomalies", len(anomalies))

st.markdown("---")

# Bar chart - Logins per user
user_counts = df['user'].value_counts().reset_index()
user_counts.columns = ['user', 'logins']
fig1 = px.bar(user_counts, x='user', y='logins', color='logins',
              title="Logins per User", text='logins')
fig1.update_traces(textposition='outside')
fig1.update_layout(showlegend=False)
st.plotly_chart(fig1, use_container_width=True)

# Pie chart - Login status
status_counts = df['status'].value_counts().reset_index()
status_counts.columns = ['status', 'count']
fig2 = px.pie(status_counts, names='status', values='count', title="Login Status Distribution")
st.plotly_chart(fig2, use_container_width=True)

# Anomalies table
if not anomalies.empty:
    st.subheader("⚠️ Detected Anomalies")
    st.dataframe(anomalies, use_container_width=True)

st.success("✅ Dashboard updated successfully!")

