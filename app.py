import streamlit as st
from googleapiclient.discovery import build

# API key
api_key = "AIzaSyDlg2UFKIdO36rW_YLxImP_ZzngN76bglI"
youtube = build('youtube', 'v3', developerKey=api_key)

st.title("YouTube AI Search - Prototype")
query = st.text_input("Enter topics you want to learn:")

if query:
    request = youtube.search().list(
        q=query,
        part="snippet",
        maxResults=5,
        type="video"
    )
    response = request.execute()
    
    st.write("Top results:")
    for item in response['items']:
        title = item['snippet']['title']
        vid = item['id']['videoId']
        url = f"https://www.youtube.com/watch?v={vid}"
        st.markdown(f"**{title}**")
        st.markdown(f"[Watch Video]({url})")
