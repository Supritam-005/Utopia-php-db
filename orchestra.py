import spotipy
from spotipy.oauth2 import SpotifyOAuth

CLIENT_ID = "4eba85d6616c4ce688be0487682bde69"
CLIENT_SECRET = "000560b877aa419ebd51b1bcbb99d38e"
REDIRECT_URI = "http://127.0.0.1:8888/callback"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope="playlist-read-private"
))

playlist_id = "0qLk49zfekBRVIWRm5O4Ww"

results = sp.playlist_tracks(playlist_id)

for item in results['items']:
    track = item['track']
    if track:
        print(track['name'], "-", track['artists'][0]['name'])