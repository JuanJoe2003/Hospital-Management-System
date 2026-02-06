from flask import Flask,send_from_directory,render_template
from flask_restful import Resource, Api
from package.patient import Patients, Patient
from package.doctor import Doctors, Doctor
from package.appointment import Appointments, Appointment
from package.common import Common
import json
from flask import request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask, render_template, request

with open('HMS\config.json') as data_file:
    config = json.load(data_file)

app = Flask(__name__, static_url_path='')
api = Api(app)

api.add_resource(Patients, '/patient')
api.add_resource(Patient, '/patient/<int:id>')
api.add_resource(Doctors, '/doctor')
api.add_resource(Doctor, '/doctor/<int:id>')
api.add_resource(Appointments, '/appointment')
api.add_resource(Appointment, '/appointment/<int:id>')
api.add_resource(Common, '/common')


@app.route('/')
def index():
    return app.send_static_file('index.html')


@app.route('/create_appointment', methods=['POST'])
def create_appointment():
    if request.method == 'POST':
        # Assuming you receive appointment data in JSON format
        data = request.json

        # Extract appointment details from the JSON data
        doctor = data.get('doctor')
        patient = data.get('patient')
        appointment_date = data.get('appointmentDate')

        # Here you can implement your logic to create the appointment
        # For example, you can save the appointment details to a database

        # After creating the appointment, send the email notification
        sender_email = 'juanosebastian111@gmail.com'
        receiver_email = 'fabiosebastian111@gmail.com'
        subject = 'New Appointment Created'
        body = f'Appointment details:\nDoctor: {doctor}\nPatient: {patient}\nDate: {appointment_date}'

        try:
            smtp_server = smtplib.SMTP('smtp.gmail.com', 587)
            smtp_server.starttls()
            smtp_server.login('juanosebastian111@gmail.com', 'nuxd zqgs mlhd kffp')  # Use your Gmail email and App Password
            smtp_server.sendmail(sender_email, receiver_email, f'Subject: {subject}\n\n{body}')
            smtp_server.quit()
            return jsonify({'message': 'Appointment created successfully and email sent'})
        except Exception as e:
            return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True,host=config['host'],port=config['port'])