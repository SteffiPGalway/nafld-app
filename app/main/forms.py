from flask_wtf import FlaskForm
from flask_babel import _, lazy_gettext as _l
from wtforms import SubmitField, RadioField, IntegerField, FloatField
from wtforms.validators import DataRequired
import sqlalchemy as sa
from app import db
from app.models import User

class NafldForm(FlaskForm):
    gender = RadioField(_l('Gender'), choices=[_l(('Male')),_l(('Female'))], validators=[DataRequired()],default='Male')
    age = IntegerField(_l('Age'), validators=[DataRequired()], default=25)
    height = FloatField(_l('Height'), validators=[DataRequired()], default=180)
    weight = FloatField(_l('Weight'), validators=[DataRequired()], default=80)
    bmi = FloatField(_l('Body Mass Index'), validators=[DataRequired()],default=24.7)
    waist_circumference = FloatField(_l('Waist Circumference'), validators=[DataRequired()], default=90)
    hip_circumference =  FloatField(_l('Hip Corcumference'), validators=[DataRequired()], default=90)
    activity = RadioField(_l('Activity'), choices=[_l(('Active')), (_l('Somehow Active')), _l(('Not Active')),_l(('Not Active at all'))], 
                          validators=[DataRequired()], default='Somehow Active')
    smoking = RadioField(_l('Smoking'), choices=[_l(('Not Smoking')), _l(('Left Smoking')), _l(('Smoking'))], 
                         validators=[DataRequired()], default='Left Smoking')
    diabetes = RadioField(_l('Diabetes'), choices=[_l(('No')),_l(('Yes'))], validators=[DataRequired()],default='No')
    hypertension = RadioField(_l('Hypertension'), choices=[_l(('No')),_l(('Yes'))], validators=[DataRequired()],default='Yes')
    hyperlipidemia = RadioField(_l('Hyperlipidemia'), choices=[_l(('No')),_l(('Yes'))], validators=[DataRequired()],default='No')
    ms = RadioField(_l('Metabolic Syndrome'), choices=[_l(('No')),_l(('Yes'))], validators=[DataRequired()],default='No')
    leukocyte = FloatField(_l('Leukocyte'), validators=[DataRequired()],default=5000)
    hemoglobin = FloatField(_l('Hemoglobin'), validators=[DataRequired()],default=14.1)
    trombosit = FloatField(_l('Trombosit'), validators=[DataRequired()],default=200)
    total_bilirubin = FloatField(_l('Total Bilirubin'), validators=[DataRequired()],default=0.9)
    direct_bilirubin = FloatField(_l('Direct Bilirubin'), validators=[DataRequired()],default=0.3)
    mcv = FloatField(_l('Mean Corpuscular Volume'), validators=[DataRequired()],default=80)
    mpv = FloatField(_l('Mean Platelet Volume'), validators=[DataRequired()],default=8.1)
    ferritin = FloatField(_l('Ferritin'), validators=[DataRequired()],default=150)
    sbp = FloatField(_l('Systolic Blood Pressure'), validators=[DataRequired()],default=110)
    dbp = FloatField(_l('Diastolic Blood Pressure'), validators=[DataRequired()],default=75)
    cholesterol = FloatField(_l('Cholesterol'), validators=[DataRequired()],default=160)
    triglycerides = FloatField(_l('Triglycerides'), validators=[DataRequired()],default=110)
    hdl = FloatField(_l('HDL'), validators=[DataRequired()],default=60)
    ldl = FloatField(_l('LDL'), validators=[DataRequired()],default=100)
    glucose = FloatField(_l('Glucose'), validators=[DataRequired()],default=90)
    hba1c = FloatField(_l('Hba1c'), validators=[DataRequired()],default=5.7)
    ast = FloatField(_l('AST'), validators=[DataRequired()],default=20)
    alt = FloatField(_l('ALT'), validators=[DataRequired()],default=33)
    alp = FloatField(_l('ALP'), validators=[DataRequired()],default=90)
    ggt = FloatField(_l('GGT'), validators=[DataRequired()],default=55)
    albumin = FloatField(_l('Albumin'), validators=[DataRequired()],default=5.4)
    ldh = FloatField(_l('LDH'), validators=[DataRequired()],default=200)
    ceruloplasmin = FloatField(_l('Ceruloplasmin'), validators=[DataRequired()],default=1.5)
    tsh = FloatField(_l('TSH'), validators=[DataRequired()],default=1.5)
    bun = FloatField(_l('BUN'), validators=[DataRequired()],default=12)
    creatinine = FloatField(_l('Creatinine'), validators=[DataRequired()],default=1.1)
    protein = FloatField(_l('Protein'), validators=[DataRequired()],default=7.1)
    inr = FloatField(_l('INR'), validators=[DataRequired()],default=1.1)
    submit = SubmitField(_l('Submit'))

    def validate_form(self):
        initial_validation = super(NafldForm, self).validate()
        print(initial_validation)
        if not initial_validation:
            return False

    def calculate_bmi(height,weight):
        try:
            if height == 0:
                bmi = 0
            elif weight == 0:
                bmi = 0
            else:
                bmi = float(weight)/((float(height)/100)**2)
        except ZeroDivisionError:
                bmi = 0
        return bmi