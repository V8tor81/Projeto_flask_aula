from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField
from wtforms.validators import DataRequired

class PostForm(FlaskForm):
    mensagem = StringField('mensagem', validators=[DataRequired()])
    submit = SubmitField('Enviar')