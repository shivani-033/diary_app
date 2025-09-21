from flask_wtf import FlaskForm
from wtforms import TextAreaField , SubmitField
from wtforms.validators import DataRequired , Length 

class DataEntryForm(FlaskForm):
    content = TextAreaField('your diary entery' , validators=[DataRequired() , Length(10)])
    submit  = SubmitField('save entry')