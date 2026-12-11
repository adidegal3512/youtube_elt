import requests
import json
import os

from dotenv import load_dotenv
load_dotenv(dotenv_path="./.env")
def get_playlist_id():
    try:
        CHANNEL_HANDLE = "MrBeast"
        API_KEY = os.getenv("API_KEY")
        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"
        
        response = requests.get(url)
        data = response.json()

        channel_items = data["items"][0]
        channel_playlist = channel_items["contentDetails"]["relatedPlaylists"]["uploads"]

        return channel_playlist
    except requests.exceptions.RequestException as e:
        raise e

def get_video_id(playlist_id):
    max_results = 50
    API_KEY = os.getenv("API_KEY")
    pageToken = None
    videos = []
    base_url = f"https://youtube.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults={max_results}&playlistId={playlist_id}&key={API_KEY}"
    try:
        while True:
            url = base_url
            if pageToken:
                url+= f"&pageToken={pageToken}"
            response = requests.get(url)
            data = response.json()
            for item in data.get("items", []):
                video_id = item["contentDetails"]["videoId"]
                videos.append(video_id)
            pageToken = data.get("nextPageToken")
            if not pageToken:
                break
        return videos
    except requests.exceptions.RequestException as e:
        raise e

  
if __name__ == "__main__":
    playlist_id = get_playlist_id()
    videos = get_video_id(playlist_id)
    print(len(videos))
    print(videos)