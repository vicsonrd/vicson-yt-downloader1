import yt_dlp
import os

def download_video(url, output_path="downloads"):
    try:
        # Create downloads folder if it doesn't exist
        os.makedirs(output_path, exist_ok=True)

        ydl_opts = {
            'outtmpl': f'{output_path}/%(title)s.%(ext)s',
            'format': 'bestvideo+bestaudio/best'
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print("✅ Download completed!")

    except Exception as e:
        print("❌ Error:", e)


if __name__ == "__main__":
    video_url = input("Enter YouTube URL: ")
    download_video(video_url)    
    