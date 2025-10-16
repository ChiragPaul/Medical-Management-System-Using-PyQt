from flask import Flask, render_template, request, redirect, url_for, flash
import db

app = Flask(__name__)
app.secret_key = 'medical_secret_key'

# Create tables if not exist
db.create_tables()

@app.route('/')
def index():
    patients_count = len(db.get_patients())
    doctors_count = len(db.get_doctors())
    appointments_count = len(db.get_appointments())
    bills_count = len(db.get_bills())
    inventory_count = len(db.get_inventory())
    return render_template('index.html', patients=patients_count, doctors=doctors_count, appointments=appointments_count, bills=bills_count, inventory=inventory_count)

@app.route('/patients', methods=['GET', 'POST'])
def patients_page():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            db.add_patient(request.form['name'], request.form['contact'], request.form['history'])
            flash('Patient added successfully!')
        elif action == 'edit':
            pid = int(request.form['id'])
            db.update_patient(pid, request.form['name'], request.form['contact'], request.form['history'])
            flash('Patient updated successfully!')
        elif action == 'delete':
            pid = int(request.form['id'])
            db.delete_patient(pid)
            flash('Patient deleted successfully!')
        return redirect(url_for('patients_page'))
    patients = db.get_patients()
    return render_template('patients.html', patients=patients)

@app.route('/doctors', methods=['GET', 'POST'])
def doctors_page():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            db.add_doctor(request.form['name'], request.form['specialty'], request.form['schedule'])
            flash('Doctor added successfully!')
        elif action == 'edit':
            did = int(request.form['id'])
            db.update_doctor(did, request.form['name'], request.form['specialty'], request.form['schedule'])
            flash('Doctor updated successfully!')
        elif action == 'delete':
            did = int(request.form['id'])
            db.delete_doctor(did)
            flash('Doctor deleted successfully!')
        return redirect(url_for('doctors_page'))
    doctors = db.get_doctors()
    return render_template('doctors.html', doctors=doctors)

@app.route('/appointments', methods=['GET', 'POST'])
def appointments_page():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            db.add_appointment(request.form['patient'], request.form['doctor'], request.form['datetime'])
            flash('Appointment scheduled successfully!')
        elif action == 'edit':
            aid = int(request.form['id'])
            db.update_appointment(aid, request.form['patient'], request.form['doctor'], request.form['datetime'])
            flash('Appointment updated successfully!')
        elif action == 'delete':
            aid = int(request.form['id'])
            db.delete_appointment(aid)
            flash('Appointment cancelled successfully!')
        return redirect(url_for('appointments_page'))
    appointments = db.get_appointments()
    return render_template('appointments.html', appointments=appointments)

@app.route('/billing', methods=['GET', 'POST'])
def billing_page():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            db.add_bill(request.form['patient'], request.form['amount'], request.form['status'])
            flash('Bill added successfully!')
        elif action == 'edit':
            bid = int(request.form['id'])
            db.update_bill(bid, request.form['patient'], request.form['amount'], request.form['status'])
            flash('Bill updated successfully!')
        elif action == 'delete':
            bid = int(request.form['id'])
            db.delete_bill(bid)
            flash('Bill deleted successfully!')
        return redirect(url_for('billing_page'))
    bills = db.get_bills()
    return render_template('billing.html', bills=bills)

@app.route('/inventory', methods=['GET', 'POST'])
def inventory_page():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            db.add_inventory(request.form['item'], request.form['quantity'], request.form['supplier'])
            flash('Item added successfully!')
        elif action == 'edit':
            iid = int(request.form['id'])
            db.update_inventory(iid, request.form['item'], request.form['quantity'], request.form['supplier'])
            flash('Item updated successfully!')
        elif action == 'delete':
            iid = int(request.form['id'])
            db.delete_inventory(iid)
            flash('Item deleted successfully!')
        return redirect(url_for('inventory_page'))
    inventory = db.get_inventory()
    return render_template('inventory.html', inventory=inventory)

if __name__ == '__main__':
    app.run(debug=True)
