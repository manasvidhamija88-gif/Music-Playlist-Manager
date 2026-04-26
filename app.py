from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

playlists = []

# Home route
@app.route('/')
def home():
    return "Server Running!"

# Create playlist
@app.route('/create_playlist', methods=['POST'])
def create_playlist():
    data = request.json

    playlist = {
        "name": data["name"],
        "songs": []
    }

    playlists.append(playlist)

    return jsonify({"message": "Playlist created!"})

# Get playlists
@app.route('/get_playlists', methods=['GET'])
def get_playlists():
    return jsonify(playlists)

# Add song
@app.route('/add_song', methods=['POST'])
def add_song():
    data = request.json

    index = int(data["index"])

    song = {
        "title": data["title"],
        "artist": data["artist"]
    }

    if index < len(playlists):
        playlists[index]["songs"].append(song)
        return jsonify({"message": "Song added!"})
    else:
        return jsonify({"error": "Invalid playlist index"}), 400

# ✅ Delete song
@app.route('/delete_song', methods=['POST'])
def delete_song():
    data = request.json

    playlist_index = int(data["playlist_index"])
    song_index = int(data["song_index"])

    if playlist_index < len(playlists):
        if song_index < len(playlists[playlist_index]["songs"]):
            playlists[playlist_index]["songs"].pop(song_index)
            return jsonify({"message": "Song deleted!"})

    return jsonify({"error": "Invalid index"}), 400


if __name__ == '__main__':
    app.run(debug=True)