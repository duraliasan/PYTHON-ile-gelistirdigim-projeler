import yt_dlp

liste = []
while True:
    sarki = input("Adres: ")
    if sarki == "0":
        break
    liste.append(sarki)

ydl_opts = {
    'outtmpl': '%(title)s.%(ext)s',
    'format': 'bestaudio/best',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }]
}
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for adres in liste:
        ydl.download(adres)
