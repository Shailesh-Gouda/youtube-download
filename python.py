from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import pandas as pd

API_KEY = "AIzaSyDNpqHuI2wfUL8JRWexywJU-lxlKFJMlvI"
youtube = build("youtube", "v3", developerKey=API_KEY)

channel_names = [
    "CodeWithHarry",
    "Kunal Kushwaha",
    "Hitesh Choudhary",
    "Anuj Bhaiya",
    "CodeEvolution",
    "Academind",
    "Web Dev Simplified",
    "ProgrammingKnowledge",
    "Simplilearn",
    "Apna College",
    "Love Babbar",
    "The Coding Train",
    "Telusko",
    "Amigoscode",
    "Java Brains",
    "Hussein Nasser",
    "Tech Dummies Narendra L",
    "Gaurav Sen",
    "Nick White",
    "Abdul Bari",
    "Back To Back SWE",
    "ByteByteGo",
    "Neso Academy",
    "Krish Naik",
    "3Blue1Brown",
    "StatQuest",
    "Data School",
    "CodeBasics",
    "Theo - t3.gg",
    "Ben Awad",
    "Jack Herrington",
    "Dev Ed"
]


rows = []

try:
    for name in channel_names:
        print(f"Processing channel: {name}")

        # 1️⃣ Search channel
        search_response = youtube.search().list(
            part="snippet",
            q=name,
            type="channel",
            maxResults=1
        ).execute()

        if not search_response["items"]:
            print("❌ Channel not found")
            continue

        channel_id = search_response["items"][0]["snippet"]["channelId"]

        # 2️⃣ Channel details
        channel_data = youtube.channels().list(
            part="snippet,statistics",
            id=channel_id
        ).execute()["items"][0]

        channel_name = channel_data["snippet"]["title"]
        subscribers = channel_data["statistics"].get("subscriberCount", 0)
        channel_views = channel_data["statistics"].get("viewCount", 0)

        # 3️⃣ Top 10 most viewed videos
        video_search = youtube.search().list(
            part="snippet",
            channelId=channel_id,
            order="viewCount",
            type="video",
            maxResults=10
        ).execute()

        video_ids = [item["id"]["videoId"] for item in video_search["items"]]

        if not video_ids:
            continue

        # 4️⃣ Video statistics
        videos = youtube.videos().list(
            part="snippet,statistics",
            id=",".join(video_ids)
        ).execute()["items"]

        for video in videos:
            rows.append({
                "Channel Name": channel_name,
                "Subscribers": subscribers,
                "Channel Views": channel_views,
                "Video Title": video["snippet"]["title"],
                "Video Views": video["statistics"].get("viewCount", 0),
                "Likes": video["statistics"].get("likeCount", 0),
                "Comments": video["statistics"].get("commentCount", 0)
            })

except HttpError as e:
    print("Request failed:", e)

# 5️⃣ Save to CSV
df = pd.DataFrame(rows)
df.to_csv("youtube__PRAVEEN.csv", index=False)

print("\n✅ Data saved to youtube_channel_top_videos.csv")
print(df.head())
