from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, Admin
from werkzeug.security import generate_password_hash,chech_password_hash
db = SQLAlchemy()

class Admin(db.Model):
    __tablename__ = 'Admin'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

def set_password(self,password):
    self.password_hash =generate_password_hash(password)
    
def set_password(self,password):
    self.password_hash =generate_password_hash(password)


    def __repr__(self):
        return f"<Admin  {self.username}>"

class Item(db.Model):
    __tablename__ = 'items'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Item {self.id} {self.title}>"
