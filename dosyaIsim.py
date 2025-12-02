import os
from mutagen.easyid3 import EasyID3

# MP3 dosyalarının olduğu klasörü buraya yaz
folder_path = "C:\\Users\\dural\\Desktop\\Yeni klasör\\Beğenilen Şarkılar"

for filename in os.listdir(folder_path):
    if filename.lower().endswith(".mp3"):
        file_path = os.path.join(folder_path, filename)
        try:
            audio = EasyID3(file_path)
            title = audio.get("title", ["Unknown"])[0]
            artist = audio.get("artist", ["Unknown"])[0]
            new_filename = f"{title} - {artist.split(" ·")[0]}.mp3"
            #new_filename = f"{title} - {artist}.mp3"
            new_file_path = os.path.join(folder_path, new_filename)

            # Aynı isimde bir dosya olup olmadığını kontrol et
            if not os.path.exists(new_file_path):
                os.rename(file_path, new_file_path)
                print(f"Yeniden adlandırıldı: {filename} -> {new_filename}")
            else:
                print(f"Dosya zaten var: {new_filename}, atlanıyor.")

        except Exception as e:
            print(f"Hata oluştu: {filename} -> {e}")

print("Tüm dosyalar işlendi.")
