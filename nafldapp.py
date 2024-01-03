import sqlalchemy as sa
import sqlalchemy.orm as so
# from app import app, db
from app import create_app, db
from app.models import User, Patient, Observation_Disorder, Observation_VitalSigns, Observation_LaboratoryData

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'sa': sa, 'so': so, 'db': db, 'User': User, 'Patient': Patient,'Observation_Disorder': Observation_Disorder,
            'Observation_VitalSigns': Observation_VitalSigns,'Observation_LabaratoryData': Observation_LaboratoryData}