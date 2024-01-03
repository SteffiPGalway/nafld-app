from flask import render_template, flash
from flask_login import login_required
from flask_babel import _
from app.main.forms import NafldForm
from app.models import Patient, Observation_Disorder, Observation_VitalSigns, Observation_LaboratoryData
import sqlalchemy as sa
from app import db
from app.main import bp
import numpy as np
import pickle as pkl
import math

model = pkl.load(open('final_model_nash_rf.pkl', 'rb'))  # opening pickle file in read mode

@bp.route('/', methods=['GET'])
def home():
    return render_template('home.html')

@bp.route('/index', methods=['GET','POST'])
@login_required
def index():
    form = NafldForm()
    if form.validate_on_submit():
        gender = 0
        if form.gender.data == 'Male':
            gender = 2
        else:
            gender = 1
        activity = 0
        if form.activity.data == 'Not Active at all':
            activity = 4
        elif form.activity.data == 'Not Active':
            activity = 3
        elif form.activity.data == 'Somehow Active':
            activity = 2
        elif form.activity.data == 'Active':
            activity = 1
        else:
            activity = 0
        smoking = 0
        if form.smoking.data == 'Smoking':
            smoking = 3
        elif form.smoking.data == 'Left Smoking':
            smoking = 2
        else:
            smoking = 1
        diabetes = 0
        if form.diabetes.data == 'Yes':
            diabetes = 1
        else:
            diabetes = 0
        hypertension = 0
        if form.hypertension.data == 'Yes':
            hypertension = 1
        else:
            hypertension = 0
        hyperlipidemia = 0
        if form.hyperlipidemia.data == 'Yes':
            hyperlipidemia = 1
        else:
            hyperlipidemia = 0
        ms = 0
        if form.ms.data == 'Yes':
            ms = 1
        else:
            ms = 0
        height = form.height.data 
        weight = form.weight.data
        bmi = calculate_bmi(height,weight)
        new_patient = Patient(gender=form.gender.data,age=form.age.data,activity=form.activity.data,smoking=form.smoking.data)
        new_vitalSigns = Observation_VitalSigns(height=form.height.data,weight=form.weight.data,bmi=bmi,waist_circumference=form.waist_circumference.data,
                                                   hip_circumference=form.hip_circumference.data,sbp=form.sbp.data,dbp=form.dbp.data)
        new_disorder = Observation_Disorder(diabetes=form.diabetes.data,hypertension=form.hypertension.data,hyperlipidemia=form.hyperlipidemia.data,metabolic_syndrome=form.ms.data)
        new_laboratory=Observation_LaboratoryData(leukocyte=form.leukocyte.data,hemoglobin=form.hemoglobin.data,trombosit=form.trombosit.data,
                                                     total_bilirubin=form.total_bilirubin.data,direct_bilirubin=form.direct_bilirubin.data,
                                                     mcv=form.mcv.data,mpv=form.mpv.data,ferritin=form.ferritin.data,cholesterol=form.cholesterol.data,
                                                     triglycerides=form.triglycerides.data,hdl=form.hdl.data,ldl=form.ldl.data,glucose=form.glucose.data,
                                                     hba1c=form.hba1c.data,ast=form.ast.data,alt=form.alt.data,alp=form.alp.data,ggt=form.ggt.data,albumin=form.albumin.data,
                                                     ldh=form.ldh.data,ceruloplasmin=form.ceruloplasmin.data,tsh=form.tsh.data,bun=form.bun.data,
                                                     creatinine=form.creatinine.data,protein=form.protein.data,inr=form.inr.data)
        db.session.add(new_patient)
        db.session.add(new_vitalSigns)
        db.session.add(new_disorder)
        db.session.add(new_laboratory)
        db.session.commit()
        flash(_('Your data has been submitted.'))

        # calculate the natural logarithms
        log_triglycerides = math.log(float(form.triglycerides.data))
        log_ggt = math.log(float(form.ggt.data))

        # converting mg/dl to mmol
        glucose = float(form.glucose.data)/18
        triglycerides = float(form.triglycerides.data)/18

        # calculating alt/ast ratio
        alt_ast_ratio = float(form.alt.data)/ float(form.ast.data)

        # Calculate the fatty liver index
        numerator = math.exp(0.953 * log_triglycerides + 0.139 * float(form.bmi.data) + 0.718 * log_ggt + 0.053 * float(form.waist_circumference.data) - 15.745)
        denominator = 1 + numerator
        FLI = (numerator / denominator) * 100
        FLI = round(FLI)

        # calculate HSI index
        HSI = (8 * alt_ast_ratio) + float(form.bmi.data)
        if form.diabetes.data == 1:
            HSI = HSI + 2
        if form.gender.data == 1:
            HSI = HSI + 2

        # calculating zju index
        zju = float(form.bmi.data) + glucose + triglycerides + (3 * alt_ast_ratio) 
        zju = round(zju, 2)
        if form.gender.data == 1:
            zju = zju + 2

        features = [np.array([gender,form.age.data,form.height.data,form.weight.data,form.bmi.data,form.waist_circumference.data,
                              form.hip_circumference.data,activity,smoking,diabetes,hypertension,hyperlipidemia,ms,
                              form.leukocyte.data,form.hemoglobin.data,form.trombosit.data,form.total_bilirubin.data,form.direct_bilirubin.data,
                              form.mcv.data,form.mpv.data,form.ferritin.data,form.sbp.data,form.dbp.data,form.cholesterol.data,form.triglycerides.data,
                              form.hdl.data,form.ldl.data,form.glucose.data,form.hba1c.data,form.ast.data,form.alt.data,form.alp.data,
                              form.ggt.data,form.albumin.data,form.ldh.data,form.ceruloplasmin.data,form.tsh.data,form.bun.data,form.creatinine.data,
                              form.protein.data,form.inr.data])]
        print(features)
        prediction = model.predict(features)
        prediction = prediction[0]
        print(prediction)
        if prediction == 1:
            prediction_text = _("You have a high risk of developing NASH.")
            return render_template('result.html', prediction_text=prediction_text,FLI=FLI,HSI=HSI,zju=zju)
        else:
            prediction_text = _("You have a low risk of developing NASH.")
            return render_template('result.html', prediction_text=prediction_text,FLI=FLI,HSI=HSI,zju=zju)
    else:
        return render_template('index.html', title='NAFLD Form',form=form)
    

@bp.route("/bmi", methods=['GET'])
def calculate_bmi(height,weight):
    try:
        if height == 0:
            bmi = 0
        elif weight == 0:
            bmi = 0
        else:
            bmi = float(weight)/((float(height)/100)**2)
            bmi = round(bmi, 2)
    except ZeroDivisionError:
        bmi = 0
    return bmi

@bp.route('/result', methods=['GET','POST'])
@login_required
def result():
    return render_template('result.html')

@bp.route("/history", methods=['GET','POST'])
@login_required
def history():
    query = sa.select(Patient).order_by(Patient.created.asc())
    patients = db.session.scalars(query).all()
    query = sa.select(Observation_VitalSigns).order_by(Observation_VitalSigns.id.asc())
    vital_signs = db.session.scalars(query).all()
    query = sa.select(Observation_Disorder).order_by(Observation_Disorder.id.asc())
    medical_histories = db.session.scalars(query).all()
    query = sa.select(Observation_LaboratoryData).order_by(Observation_LaboratoryData.id.asc())
    laboratories = db.session.scalars(query).all()
    return render_template('history.html', title='Past Patients', patients=patients,vital_signs=vital_signs,
                           medical_histories=medical_histories,laboratories=laboratories)

@bp.route("/details/<id>", methods=['GET'])
@login_required
def details(id):
    patient = db.first_or_404(sa.select(Patient).where(Patient.id == id))
    vital_sign = db.first_or_404(sa.select(Observation_VitalSigns).where(Observation_VitalSigns.id == id))
    medical_history = db.first_or_404(sa.select(Observation_Disorder).where(Observation_Disorder.id == id))
    laboratory = db.first_or_404(sa.select(Observation_LaboratoryData).where(Observation_LaboratoryData.id == id))
    return render_template('details.html', title='Patient Details',patient=patient,vital_sign=vital_sign,
                           medical_history=medical_history,laboratory=laboratory)
