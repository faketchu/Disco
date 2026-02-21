import yt_dlp


def baixar_audio(url):
    options = {
        'format': 'bestaudio/best',  #melhorqualidade
        'outtmpl': '%(title)s.%(ext)s',  # Corrigido: era outtmp1
        'postprocessors': [{  # Necessário para converter para mp3
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])


audio_url = "https://youtu.be/V141wUSkTfk?si=8PVEbKEIHdosdkS6"
baixar_audio(audio_url)
