import requests
import os
from pathlib import Path
from bs4 import BeautifulSoup


def download_lyrics(artist, music_name, url):
    response = requests.get(url)
    bs = BeautifulSoup(response.text,"html.parser")
    lyric = bs.select_one(".Lyrics__Container-sc-68a46031-1")
    lyric.select_one(".LyricsHeader__Container-sc-6f4ef545-1").decompose()
    lyric = lyric.get_text(separator="\n")
    folder_name = f"songs/{artist}/lyrics"
    os.makedirs(folder_name, exist_ok=True)
    file_name = f"{music_name}.txt"
    file_path = os.path.join(folder_name, file_name)
    with open(file_path, 'w', encoding="utf-8") as file:
        file.write(lyric)


def download_images(link_for_image, music_name, artist):
    folder_name = f"songs/{artist}/images"
    os.makedirs(folder_name, exist_ok=True)
    path_obj = Path(link_for_image)
    extension = path_obj.suffix
    file_name = f"{music_name}{extension}"
    file_path = os.path.join(folder_name, file_name)
    response = requests.get(link_for_image)
    response.raise_for_status()
    with open(file_path, 'wb') as file:
        file.write(response.content)