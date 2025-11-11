import streamlit as st
from googleapiclient.discovery import build

# Sidebar Instructions
with st.sidebar:
    st.header("🎬 How to use")
    st.markdown("""
    1. Type the topics you want to learn (e.g., *Python loops, functions, datatypes*)  
    2. Click Enter 🔍  
    3. Explore the exact YouTube videos that match your topics.  
    """)
    st.markdown("---")
    st.write("💡 *Tip:* Try adding specific terms for better results.")


# API key
api_key = "AIzaSyDlg2UFKIdO36rW_YLxImP_ZzngN76bglI"
youtube = build('youtube', 'v3', developerKey=api_key)

st.title("YouTube AI Search - Innovated by Ilakkiyaa")
query = st.text_input("Enter topics you want to learn:")
max_results=st.slider("Number of results to show",min_value=1,max_value=20,value=5)
duration_filter=st.radio(
    "Select video duration :",
    ("Any", "Short (<4 min)", "Medium (4-20 min)", "Long (>20 min) ")
)

content_type=st.radio(
    "select content type : ",
    ("Any","Shorts","Regular videos")
)

st.markdown("""
    <style>
    .video-card {
        padding: 15px;
        margin-bottom: 12px;
        border-radius: 12px;
        background-color: #f9f9f9;
        transition: 0.3s;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
    }
    .video-card:hover {
        transform: scale(1.02);
        background-color: #f1f1ff;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    .top-pick {
        background-color: #fff3e0 !important;
        border-left: 6px solid #ff8c00;
    }
    .video-title {
        font-size: 18px;
        font-weight: 600;
        color: #333;
    }
    .video-channel {
        font-size: 14px;
        color: #666;
    }
    </style>
""", unsafe_allow_html=True)

if query:
     # 🔹 Convert duration label to API parameter
    video_duration = None
    if duration_filter == "Short (<4 min)":
        video_duration = "short"
    elif duration_filter == "Medium (4–20 min)":
        video_duration = "medium"
    elif duration_filter == "Long (>20 min)":
        video_duration = "long"

    # Set videoType parameter based on selection
    video_type_param = None
    if content_type == "Shorts":
        video_type_param = "any"  # We'll filter by duration <= 60s later
    elif content_type == "Regular Videos":
        video_type_param = "any"  # We'll filter by duration > 60s later

    # 🔹 YouTube API request 
    request = youtube.search().list(
        q=query,
        part="snippet",
        maxResults=max_results,
        type="video",
        videoDuration=video_duration if video_duration else None 
    )
    response = request.execute()
    
    st.write("Top results:")
    # 🔹 Filter items by content_type (Shorts / Regular Videos)
    filtered_items = []
    for item in response['items']:
        # Example simple filter using title or duration
        if content_type == "Shorts" and "short" in item['snippet']['title'].lower():
            filtered_items.append(item)
        elif content_type == "Regular Videos" and "short" not in item['snippet']['title'].lower():
            filtered_items.append(item)
        elif content_type == "Any":
            filtered_items.append(item)

    # 🔹 Loop through filtered_items to display cards
# Loop through videos and show as cards
    for idx, item in enumerate(response['items']):
        title = item['snippet']['title']
        channel = item['snippet']['channelTitle']
        vid = item['id']['videoId']
        thumbnail_url = item['snippet']['thumbnails']['medium']['url']
        url = f"https://www.youtube.com/watch?v={vid}"

        card_class = "video-card top-pick" if idx < 3 else "video-card"

        st.markdown(
            f"""
            <div class="{card_class}" style="display: flex; align-items: center;">
                <img src="{thumbnail_url}" style="width: 150px; height: auto; margin-right: 15px; border-radius: 8px;">
                <div>
                    <div class="video-title">{title}</div>
                    <div class="video-channel">📺 {channel}</div>
                    <a href="{url}" target="_blank">▶ Watch Video</a>
                </div>
            </div>
            """,
        unsafe_allow_html=True
    )

    #for item in response['items']:
     #   title = item['snippet']['title']
        #vid = item['id']['videoId']
        #url = f"https://www.youtube.com/watch?v={vid}"
        #st.markdown(f"**{title}**")
        #st.markdown(f"[Watch Video]({url})")
