from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField
from wtforms.validators import DataRequired,Email,Length

class RegistrationForm(FlaskForm):
    name=StringField("Full Name", validators=[DataRequired(message="We need your name, it cannot be empty")])
    email=StringField("Email",validators=[DataRequired(message="Email message is required"), Email(message="That does,t  look a  valid  email")])
    password=PasswordField("Password",validators=[DataRequired(message="Password is  required"),Length(min=6)])
    submit=SubmitField("Regster")
    