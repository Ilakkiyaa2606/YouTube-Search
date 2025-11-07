from googleapiclient.discovery import build

# 🔑 Replace with your actual API key
api_key = "AIzaSyDlg2UFKIdO36rW_YLxImP_ZzngN76bglI"

# Build the YouTube API service
youtube = build('youtube', 'v3', developerKey=api_key)

# Ask the user what they want to search
query = input("What do you want to learn on YouTube? ")

# Send the search request
request = youtube.search().list(
    q=query,
    part="snippet",
    maxResults=5,  # number of results you want
    type="video"
)
response = request.execute()

# Show the top 5 video results
print("\nTop results for:", query)
print("-" * 50)
for item in response['items']:
    video_title = item['snippet']['title']
    video_id = item['id']['videoId']
    video_url = f"https://www.youtube.com/watch?v={video_id}"
    print(video_title)
    print(video_url)
    print()
