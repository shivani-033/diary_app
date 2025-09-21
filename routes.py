# from flask import Flask , render_template , redirect , request , url_for, session

# from flask import render_template, redirect, url_for, request
# from . import db
# from .models import DiaryContent
# from .forms import DataEntryForm
# from . import create_app
# # from . import app , db

# # app = Flask(__name__)
# app = create_app()

# @app.route('/')
# def home():
#     entries = DiaryContent.query.all()
#     return render_template('home.html', entries=entries)

# @app.route('/add', methods=['GET', 'POST'])
# def add_entry():
#     form = DataEntryForm()
#     if form.validate_on_submit():
#         new_entry = DiaryContent(content=form.content.data)
#         db.session.add(new_entry)
#         db.session.commit()
#         return redirect(url_for('home'))
#     return render_template('add_entry.html', form=form)

# if __name__ == '__main__':
#     app.run(debug=True)
from flask import current_app, render_template, redirect, url_for
from . import db
from .models import DiaryContent
from .forms import DataEntryForm

def register_routes(app):
    @app.route('/')
    def home():
        entries = DiaryContent.query.all()
        return render_template('home.html', entries=entries)

    @app.route('/add', methods=['GET', 'POST'])
    def add_entry():
        form = DataEntryForm()
        if form.validate_on_submit():
            new_entry = DiaryContent(content=form.content.data)
            db.session.add(new_entry)
            db.session.commit()
            return redirect(url_for('home'))
        return render_template('add_entry.html', form=form)

