from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Criar instância do SQLAlchemy
db = SQLAlchemy(app)

from routes import aluno_routes

if __name__ == '__main__':
    # Criando banco de dados
    with app.app_context():
        db.create_all()
    app.run(debug=True)
