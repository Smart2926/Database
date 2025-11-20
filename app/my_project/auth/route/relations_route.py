from flask import Blueprint
from app.my_project.auth.controller.relations_controller import RelationsController

relations_bp = Blueprint("relations", __name__, url_prefix="/api/relations")

relations_bp.get("/users-with-playlists")(RelationsController.users_with_playlists)
relations_bp.get("/artists-with-songs")(RelationsController.artists_with_songs)
relations_bp.get("/labels-with-albums")(RelationsController.labels_with_albums)
relations_bp.get("/albums-with-songs")(RelationsController.albums_with_songs)
relations_bp.get("/songs-with-playlists")(RelationsController.songs_with_playlists)
relations_bp.get("/users-with-listened-songs")(RelationsController.users_with_listened_songs)
