from flask_wtf import FlaskForm
from wtforms import SelectField, SubmitField
from wtforms.validators import InputRequired, DataRequired

class UserInputForm(FlaskForm):
    county = SelectField("County", coerce=int, validators=[InputRequired()])
    is_business = SelectField("Is Business", coerce=int, validators=[InputRequired()])
    product_type = SelectField("Product Type", coerce=int, validators=[InputRequired()])
    installed_capacity = SelectField("Installed Capacity (MW)", coerce=float, validators=[InputRequired()])
    submit = SubmitField("Run Prediction")

