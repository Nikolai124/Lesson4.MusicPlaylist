import requests
import argparse
import os
from dotenv import load_dotenv


def get_music_by_id(api_key, music_id):
    url = f"https://api.genius.com/songs/{music_id}"
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    song_info = response.json()['response']['song']
    music_name = song_info['title']
    artist = song_info['artist_names']
    link_for_text = song_info['url']
    link_for_image = song_info['header_image_url']
    release_date = song_info['release_date_for_display']
    print(f"Название: {music_name} \nМузыкант: {artist} \nСсылка на текст: {link_for_text} \nСсылка на изображение: {link_for_image} \nДата выхода: {release_date} \n")


def main():
    load_dotenv()
    api_key = os.getenv('API_KEY')
    parser = argparse.ArgumentParser(description="ищет песню по её id")
    parser.add_argument("-m", "--music_id_song", help="Введите id песни", required=True)
    args = parser.parse_args()
    get_music_by_id(api_key, args.music_id_song)


if __name__ == '__main__':
    main()