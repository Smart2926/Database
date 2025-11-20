from flask import Flask
from app.my_project.auth.route.label_route import label_bp
from app.my_project.auth.route.user_route import user_bp
from app.my_project.auth.route.song_route import song_bp
from app.my_project.auth.route.relations_route import relations_bp

def create_app():
    app = Flask(__name__)

    app.register_blueprint(label_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(song_bp)
    app.register_blueprint(relations_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
