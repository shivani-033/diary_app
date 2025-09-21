from flask import Flask , render_template ,redirect , request , url_for , session
from personal_diary_app import create_app  , db
# from . import db
class DiaryContent(db.Model):
    id = db.Column(db.Integer , primary_key = True)
    content = db.Column(db.String(50) , nullable = False)