app='Hello Heroes'
print(app)
```python
class Video:
    def __init__(self, video_id, video_url):
        self.video_id = video_id
        self.video_url = video_url

class TikTokApp:
    def __init__(self):
        self.saved_videos = []

    def save_video(self, video_id, video_url):
        new_video = Video(video_id, video_url)
        self.saved_videos.append(new_video)
        print(f"Video with ID {video_id} saved successfully!")

    def display_saved_videos(self):
        if not self.saved_videos:
            print("No videos saved yet.")
        else:
            print("Saved Videos:")
            for video in self.saved_videos:
                print(f"Video ID: {video.video_id}, Video URL: {video.video_url}")

# Sample Usage
tiktok_app = TikTokApp()
tiktok_app.save_video(1, "https://www.example.com/video1")
tiktok_app.save_video(2, "https://www.example.com/video2")
tiktok_app.display_saved_videos()