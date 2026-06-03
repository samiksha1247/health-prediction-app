from flask import Flask,render_template, request, redirect, flash
from models import db, Patient
from ml.predictor import predict_health
from flask import session



app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'secret'

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/add', methods=['GET', 'POST'])
def add_patient():

    if request.method == 'POST':

        fullname = request.form['fullname']
        dob = request.form['dob']
        email = request.form['email']

        glucose = float(request.form['glucose'])
        haemoglobin = float(request.form['haemoglobin'])
        cholesterol = float(request.form['cholesterol'])

        # Validation
        if not (50 <= glucose <= 500):
            flash("Glucose must be between 50 and 500 mg/dL", "danger")
            return redirect('/add')

        if not (5 <= haemoglobin <= 25):
            flash("Haemoglobin must be between 5 and 25 g/dL", "danger")
            return redirect('/add')

        if not (50 <= cholesterol <= 500):
            flash("Cholesterol must be between 50 and 500 mg/dL", "danger")
            return redirect('/add')

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        session['patient_data'] = {
            'fullname': fullname,
            'dob': dob,
            'email': email,
            'glucose': glucose,
            'haemoglobin': haemoglobin,
            'cholesterol': cholesterol,
            'remarks': remarks
        }

        return render_template(
            'result.html',
            patient=session['patient_data']
        )

    return render_template('add_patient.html')

@app.route('/save')
def save_patient():

    data = session.get('patient_data')

    if not data:
        return redirect('/add')

    patient = Patient(
        fullname=data['fullname'],
        dob=data['dob'],
        email=data['email'],
        glucose=data['glucose'],
        haemoglobin=data['haemoglobin'],
        cholesterol=data['cholesterol'],
        remarks=data['remarks']
    )

    db.session.add(patient)
    db.session.commit()

    flash("Record Saved Successfully!", "success")

    session.pop('patient_data', None)

    return redirect('/history')


@app.route('/patients')
def patients():

    search = request.args.get('search', '')
    prediction = request.args.get('prediction', '')

    query = Patient.query

    if search:
        query = query.filter(
            Patient.fullname.ilike(f'%{search}%')
        )

    if prediction:
        query = query.filter(
            Patient.remarks.ilike(f'%{prediction}%')
        )

    patients = query.order_by(
        Patient.id.desc()
    ).all()

    return render_template(
        'patients.html',
        patients=patients
    )

@app.route('/history')
def history():

    patients = Patient.query.order_by(
        Patient.id.desc()
    ).all()

    return redirect('/patients')
    

@app.route('/delete/<int:id>')
def delete_patient(id):

    patient = Patient.query.get_or_404(id)

    db.session.delete(patient)
    db.session.commit()

    return redirect('/patients')

if __name__ == '__main__':
    app.run(debug=True)