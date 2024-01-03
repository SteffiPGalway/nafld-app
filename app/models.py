from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timezone
from flask_login import UserMixin
from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db, login, app
from time import time
import jwt

class User(UserMixin, db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True,unique=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), index=True,unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def get_reset_password_token(self, expires_in=600):
        return jwt.encode(
            {'reset_password': self.id, 'exp': time() + expires_in},
            app.config['SECRET_KEY'], algorithm='HS256')
    
    @staticmethod
    def verify_reset_password_token(token):
        try:
            id = jwt.decode(token, app.config['SECRET_KEY'],
                            algorithms=['HS256'])['reset_password']
        except:
            return
        return db.session.get(User, id)

    def __repr__(self):
        return '<User {}>'.format(self.username)
    
@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))
    
class Patient(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    gender: so.Mapped[str] = so.mapped_column(sa.String(10))
    age: so.Mapped[int] = so.mapped_column(sa.Integer)
    activity: so.Mapped[str] = so.mapped_column(sa.String(30))
    smoking: so.Mapped[str] = so.mapped_column(sa.String(30))
    created: so.Mapped[datetime] = so.mapped_column(index=True, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return '<Patient {}>'.format(self.gender)

class Observation_VitalSigns(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    height: so.Mapped[float] = so.mapped_column(sa.Float)
    weight: so.Mapped[float] = so.mapped_column(sa.Float)
    bmi: so.Mapped[float] = so.mapped_column(sa.Float)
    waist_circumference: so.Mapped[float] = so.mapped_column(sa.Float)
    hip_circumference: so.Mapped[float] = so.mapped_column(sa.Float)
    sbp: so.Mapped[float] = so.mapped_column(sa.Float)
    dbp: so.Mapped[float] = so.mapped_column(sa.Float)

    def __repr__(self):
        return '<Observation_VitalSigns {}>'.format(self.height)

class Observation_Disorder(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    diabetes: so.Mapped[str] = so.mapped_column(sa.String(10))
    hypertension: so.Mapped[str] = so.mapped_column(sa.String(10))
    hyperlipidemia: so.Mapped[str] = so.mapped_column(sa.String(10))
    metabolic_syndrome: so.Mapped[str] = so.mapped_column(sa.String(10))

    def __repr__(self):
        return '<Observation_Disorder {}>'.format(self.diabetes)
    
class Observation_LaboratoryData(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    leukocyte: so.Mapped[float] = so.mapped_column(sa.Float)
    hemoglobin: so.Mapped[float] = so.mapped_column(sa.Float)
    trombosit: so.Mapped[float] = so.mapped_column(sa.Float)
    total_bilirubin: so.Mapped[float] = so.mapped_column(sa.Float)
    direct_bilirubin: so.Mapped[float] = so.mapped_column(sa.Float)
    mcv: so.Mapped[float] = so.mapped_column(sa.Float)
    mpv: so.Mapped[float] = so.mapped_column(sa.Float)
    ferritin: so.Mapped[float] = so.mapped_column(sa.Float)
    cholesterol: so.Mapped[float] = so.mapped_column(sa.Float)
    triglycerides: so.Mapped[float] = so.mapped_column(sa.Float)
    hdl: so.Mapped[float] = so.mapped_column(sa.Float)
    ldl: so.Mapped[float] = so.mapped_column(sa.Float)
    glucose: so.Mapped[float] = so.mapped_column(sa.Float)
    hba1c: so.Mapped[float] = so.mapped_column(sa.Float)
    ast: so.Mapped[float] = so.mapped_column(sa.Float)
    alt: so.Mapped[float] = so.mapped_column(sa.Float)
    alp: so.Mapped[float] = so.mapped_column(sa.Float)
    ggt: so.Mapped[float] = so.mapped_column(sa.Float)
    albumin: so.Mapped[float] = so.mapped_column(sa.Float)
    ldh: so.Mapped[float] = so.mapped_column(sa.Float)
    ceruloplasmin: so.Mapped[float] = so.mapped_column(sa.Float)
    tsh: so.Mapped[float] = so.mapped_column(sa.Float)
    bun: so.Mapped[float] = so.mapped_column(sa.Float)
    creatinine: so.Mapped[float] = so.mapped_column(sa.Float)
    protein: so.Mapped[float] = so.mapped_column(sa.Float)
    inr: so.Mapped[float] = so.mapped_column(sa.Float)


    def __repr__(self):
        return '<Observation_LaboratoryData {}>'.format(self.leukocyte)

    