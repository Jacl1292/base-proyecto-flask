from flask import Flask, jsonify, request, render_template
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity, create_access_token
from models import db

app = Flask(__name__)

app.config['DEBUG']= True
app.config['ENV']= 'development'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= False
app.config['SQLALCHEMY_DATABASE_URI']= 'sqlite:///db.sqlite3'
app.config["JWT_SECRET_KEY"] = "super-secret"  # Change this!

db.init_app(app)

migrate = Migrate (app,db)
bcrypt = Bcrypt(app)
CORS(app)
jwt = JWTManager(app)


@app.route('/')
def main():
    return render_template('index.html')



if __name__ == "__main__":
    app.run()