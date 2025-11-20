from flask import jsonify
from app.my_project.auth.dao.user_playlist_dao import UserPlaylistDAO
from app.my_project.auth.dao.artist_song_dao import ArtistSongDAO
from app.my_project.auth.dao.label_album_dao import LabelAlbumDAO
from app.my_project.auth.dao.album_song_dao import AlbumSongDAO
from app.my_project.auth.dao.song_playlist_dao import SongPlaylistDAO
from app.my_project.auth.dao.user_listening_dao import UserListeningDAO

class RelationsController:

    @staticmethod
    def users_with_playlists():
        data = UserPlaylistDAO.find_users_with_playlists()
        # DTO -> dict
        result = []
        for u in data:
            result.append({
                "userId": u.user_id,
                "username": u.username,
                "playlists": [p.__dict__ for p in u.playlists]
            })
        return jsonify(result), 200

    @staticmethod
    def artists_with_songs():
        data = ArtistSongDAO.find_artists_with_songs()
        result = []
        for a in data:
            result.append({
                "artistId": a.artist_id,
                "name": a.name,
                "songs": [s.__dict__ for s in a.songs]
            })
        return jsonify(result), 200

    @staticmethod
    def labels_with_albums():
        return jsonify(LabelAlbumDAO.find_labels_with_albums()), 200

    @staticmethod
    def albums_with_songs():
        return jsonify(AlbumSongDAO.find_albums_with_songs()), 200

    @staticmethod
    def songs_with_playlists():
        return jsonify(SongPlaylistDAO.find_songs_with_playlists()), 200

    @staticmethod
    def users_with_listened_songs():
        return jsonify(UserListeningDAO.find_users_with_listened_songs()), 200
