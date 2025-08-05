import requests
from bs4 import BeautifulSoup
import lxml
import spotipy
from spotipy.oauth2 import SpotifyOAuth

userdate = input("What year do you want to travel to? Type the date in this format YYYY-MM-DD: ")

year = userdate[:4]

url = f"https://www.billboard.com/charts/hot-100/{userdate}"

header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"}

response = requests.get(url=url, headers = header)

soup = BeautifulSoup(response.content, "lxml")
songs=[]
for item in soup.select("li ul li h3"):
    song = item.get_text(strip=True)
    songs.append(song)


scope="playlist-modify-private"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))
user_id = sp.me()['id']
playlist =sp.user_playlist_create(
    user=user_id,
    name = f"Top 100 Billboard-{userdate}",
    public=False,
    description=f"Top 100 billboard songs on this date in the past {userdate}"

)
playlist_id =playlist['id']
# track_name = "Northern Attitude"
# Year = 2022
track_uri_list=[]
for song in songs:
    query = f"track: {song} year: {year}"
    result = sp.search(q = query, limit=3, type="track")
    track = result['tracks']['items'][0]["uri"]
    track_uri_list.append(track)


print(len(track_uri_list))


# print(track["uri"])
# print(track["artists"][0]["name"])


sp.playlist_add_items(
    playlist_id=playlist_id,
    items = track_uri_list
)
