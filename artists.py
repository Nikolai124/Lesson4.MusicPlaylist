import requests
import argparse
import os
from dotenv import load_dotenv
from tools import download_lyrics, download_images


def get_music_info(api_key, music_id):
    url = f"https://api.genius.com/artists/{music_id}/songs"
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    musics = response.json()
    for music in musics['response']['songs']:
        music_name = music['title']
        artist = music['artist_names']
        link_for_text = music['url']
        link_for_image = music['header_image_url']
        release_date = music['release_date_for_display']
        print(f"Название: {music_name} \nМузыкант: {artist} \nСсылка на текст: {link_for_text} \nСсылка на изображение: {link_for_image} \nДата выхода: {release_date} \n")
        download_images(link_for_image, music_name, artist)
        download_lyrics(artist, music_name, link_for_text)


def main():
    load_dotenv()
    api_key = os.getenv('API_KEY')
    parser = argparse.ArgumentParser(description="ищет песню по автору")
    parser.add_argument("-m", "--music_id_author", help="Введите id автора", required=True)
    args = parser.parse_args()
    get_music_info(api_key, args.music_id_author)


if __name__ == '__main__':
    main()