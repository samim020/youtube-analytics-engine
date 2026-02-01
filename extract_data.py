from googleapiclient.discovery import build

import config  # Import your hidden file

# 1. Setup (Use the variable from config.py)
api_key = config.API_KEY
youtube = build('youtube', 'v3', developerKey=api_key)

# 2. The Request (Ask YouTube for data)
request = youtube.channels().list(
    part="statistics",
    id="UC4LbBChtcvzepRox0ODSjUg" 
)

# 3. The Response (Get the data)
response = request.execute()

# 4. Print it nicely
print("--- Channel Stats ---")
stats = response['items'][0]['statistics']
print(f"Views: {stats['viewCount']}")
print(f"Subscribers: {stats['subscriberCount']}")
print(f"Video Count: {stats['videoCount']}")