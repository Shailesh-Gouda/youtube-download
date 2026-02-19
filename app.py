import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ------------------------
# PAGE CONFIG
# ------------------------
st.set_page_config(
    page_title="YouTube Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------------
# DASHBOARD TITLE
# ------------------------
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>📊 YouTube Analytics Dashboard</h1>", unsafe_allow_html=True)
st.write("Upload your CSV file containing channel and video data to visualize analytics.")

# ------------------------
# CSV UPLOAD
# ------------------------
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.success("CSV loaded successfully ✅")

    if "Channel Name" in df.columns:

        # ------------------------
        # CHANNEL SELECTBOX
        # ------------------------
        channel_list = sorted(df["Channel Name"].unique())
        selected_channel = st.selectbox("Select a Channel", channel_list)

        # FILTER DATA FOR SELECTED CHANNEL
        channel_df = df[df["Channel Name"] == selected_channel]
        subscribers = int(channel_df["Subscribers"].iloc[0])
        channel_views = int(channel_df["Channel Views"].iloc[0])
        total_videos = int(channel_df["Total Videos"].iloc[0]) if "Total Videos" in channel_df.columns else len(channel_df)

        # ------------------------
        # KPI METRIC CARDS
        # ------------------------
        st.markdown("### 📈 Key Metrics")
        kpi1, kpi2, kpi3 = st.columns(3)

        kpi1.metric("👥 Subscribers", f"{subscribers:,}")
        kpi2.metric("👀 Total Views", f"{channel_views:,}")
        kpi3.metric("🎥 Total Videos", f"{total_videos}")

        # ------------------------
        # LAYOUT FOR CHARTS
        # ------------------------
        st.markdown("### 🔥 Video & Channel Analytics")
        left_col, right_col = st.columns([1, 1.5])  # left small, right bigger

        # ------------------------
        # LEFT: Top 10 Videos Likes
        # ------------------------
        with left_col:
            st.markdown(f"#### Likes per Video - {selected_channel}")
            top_videos = channel_df[["Video Title", "Likes"]].copy()
            top_videos["Likes"] = top_videos["Likes"].astype(int)
            top_videos = top_videos.sort_values("Likes", ascending=True).tail(10)

            plt.figure(figsize=(6, 4))
            plt.barh(top_videos["Video Title"], top_videos["Likes"], color="#311BB1")
            plt.xlabel("Likes")
            plt.ylabel("Video Title")
            plt.tight_layout()
            st.pyplot(plt)
            plt.clf()

        # ------------------------
        # RIGHT: Likes & Views per Channel
        # ------------------------
        with right_col:
            st.markdown("#### Total Likes & Views per Channel")
            channel_summary = df.groupby("Channel Name")[["Likes", "Video Views"]].sum().reset_index()
            channel_summary["Likes"] = channel_summary["Likes"].astype(int)
            channel_summary["Video Views"] = channel_summary["Video Views"].astype(int)

            x = np.arange(len(channel_summary))
            width = 0.35

            plt.figure(figsize=(10, 5))
            plt.bar(x - width/2, channel_summary["Likes"], width, label="Likes", color="#4CAF50")
            plt.bar(x + width/2, channel_summary["Video Views"], width, label="Views", color="#2196F3")
            plt.xticks(x, channel_summary["Channel Name"], rotation=45, ha="right")
            plt.ylabel("Count")
            plt.title("Total Likes & Views per Channel")
            plt.legend()
            plt.tight_layout()
            st.pyplot(plt)
            plt.clf()

        # ------------------------
        # VIDEO TABLE
        # ------------------------
        st.markdown(f"### 📄 Videos for {selected_channel}")
        st.dataframe(
            channel_df[["Video Title", "Video Views", "Likes", "Comments"]].sort_values("Video Views", ascending=False)
        )

    else:
        st.error("❌ 'Channel Name' column not found in CSV")

else:
    st.info("Please upload a CSV file to start the dashboard.")
