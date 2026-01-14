import requests
import argparse
import os
from dotenv import load_dotenv
from tools import download_lyrics, download_images


def get_music_by_search(api_key, search):
    url = "https://api.genius.com/search"
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    params = {
        "q":search
    }
    response = requests.get(url, headers=headers, params=params)
    song_info = response.json()['response']['hits']
    for song in song_info:
        music_name = song['result']['title']
        artist = song['result']['artist_names']
        link_for_text = song['result']['url']
        link_for_image = song['result']['header_image_url']
        release_date = song['result']['release_date_for_display']
        print(f"Название: {music_name} \nМузыкант: {artist} \nСсылка на текст: {link_for_text} \nСсылка на изображение: {link_for_image} \nДата выхода: {release_date} \n")
        download_lyrics(artist, music_name, link_for_text)
        download_images(link_for_image, music_name, artist)

    
def main():
    load_dotenv()
    api_key = os.getenv('API_KEY')
    parser = argparse.ArgumentParser(description="ищет песню по названию")
    parser.add_argument("-m", "--music_name", help="Введите название песни", required=True)
    args = parser.parse_args()
    get_music_by_search(api_key, args.music_name)


if __name__ == '__main__':
    main()