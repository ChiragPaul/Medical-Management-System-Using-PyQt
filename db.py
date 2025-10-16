import subprocess
import json
import mysql.connector
from mysql.connector import Error

def create_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='medical_db',
            user='root',
            password='12345'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error: {e}")
        return None

def create_tables():
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        # Patients table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                contact VARCHAR(255),
                history TEXT
            )
        """)
        # Doctors table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS doctors (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                specialty VARCHAR(255),
                schedule TEXT
            )
        """)
        # Appointments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                id INT AUTO_INCREMENT PRIMARY KEY,
                patient VARCHAR(255),
                doctor VARCHAR(255),
                datetime DATETIME
            )
        """)
        # Bills table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bills (
                id INT AUTO_INCREMENT PRIMARY KEY,
                patient VARCHAR(255),
                amount DECIMAL(10,2),
                status VARCHAR(50)
            )
        """)
        # Inventory table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS inventory (
                id INT AUTO_INCREMENT PRIMARY KEY,
                item VARCHAR(255) NOT NULL,
                quantity INT,
                supplier VARCHAR(255)
            )
        """)
        connection.commit()
        cursor.close()
        connection.close()

def get_patients():
    try:
        result = subprocess.run(['java', '-cp', '.;mysql-connector-j-8.0.33.jar', 'Patient', 'view'], capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Java Patient program error: {result.stderr}")
            return []
        patients_json = result.stdout.strip()
        try:
            patients = json.loads(patients_json)
            return patients
        except json.JSONDecodeError as jde:
            print(f"JSON decode error: {jde}")
            print(f"Output was: {patients_json}")
            return []
    except Exception as e:
        print(f"Error getting patients: {e}")
        return []

def add_patient(name, contact, history):
    try:
        subprocess.run(['java', '-cp', '.;mysql-connector-j-8.0.33.jar', 'Patient', 'add', name, contact, history], check=True)
    except Exception as e:
        print(f"Error adding patient: {e}")

def update_patient(pid, name, contact, history):
    try:
        subprocess.run(['java', '-cp', '.;mysql-connector-j-8.0.33.jar', 'Patient', 'update', str(pid), name, contact, history], check=True)
    except Exception as e:
        print(f"Error updating patient: {e}")

def delete_patient(pid):
    try:
        subprocess.run(['java', '-cp', '.;mysql-connector-j-8.0.33.jar', 'Patient', 'delete', str(pid)], check=True)
    except Exception as e:
        print(f"Error deleting patient: {e}")

# Similar functions for doctors, appointments, bills, inventory

def get_doctors():
    connection = create_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM doctors")
        doctors = cursor.fetchall()
        cursor.close()
        connection.close()
        return doctors
    return []

def add_doctor(name, specialty, schedule):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO doctors (name, specialty, schedule) VALUES (%s, %s, %s)", (name, specialty, schedule))
        connection.commit()
        cursor.close()
        connection.close()

def update_doctor(did, name, specialty, schedule):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("UPDATE doctors SET name=%s, specialty=%s, schedule=%s WHERE id=%s", (name, specialty, schedule, did))
        connection.commit()
        cursor.close()
        connection.close()

def delete_doctor(did):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM doctors WHERE id=%s", (did,))
        connection.commit()
        cursor.close()
        connection.close()

def get_appointments():
    connection = create_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM appointments")
        appointments = cursor.fetchall()
        cursor.close()
        connection.close()
        return appointments
    return []

def add_appointment(patient, doctor, datetime):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO appointments (patient, doctor, datetime) VALUES (%s, %s, %s)", (patient, doctor, datetime))
        connection.commit()
        cursor.close()
        connection.close()

def update_appointment(aid, patient, doctor, datetime):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("UPDATE appointments SET patient=%s, doctor=%s, datetime=%s WHERE id=%s", (patient, doctor, datetime, aid))
        connection.commit()
        cursor.close()
        connection.close()

def delete_appointment(aid):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM appointments WHERE id=%s", (aid,))
        connection.commit()
        cursor.close()
        connection.close()

def get_bills():
    connection = create_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM bills")
        bills = cursor.fetchall()
        cursor.close()
        connection.close()
        return bills
    return []

def add_bill(patient, amount, status):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO bills (patient, amount, status) VALUES (%s, %s, %s)", (patient, amount, status))
        connection.commit()
        cursor.close()
        connection.close()

def update_bill(bid, patient, amount, status):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("UPDATE bills SET patient=%s, amount=%s, status=%s WHERE id=%s", (patient, amount, status, bid))
        connection.commit()
        cursor.close()
        connection.close()

def delete_bill(bid):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM bills WHERE id=%s", (bid,))
        connection.commit()
        cursor.close()
        connection.close()

def get_inventory():
    connection = create_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM inventory")
        inventory = cursor.fetchall()
        cursor.close()
        connection.close()
        return inventory
    return []

def add_inventory(item, quantity, supplier):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO inventory (item, quantity, supplier) VALUES (%s, %s, %s)", (item, quantity, supplier))
        connection.commit()
        cursor.close()
        connection.close()

def update_inventory(iid, item, quantity, supplier):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("UPDATE inventory SET item=%s, quantity=%s, supplier=%s WHERE id=%s", (item, quantity, supplier, iid))
        connection.commit()
        cursor.close()
        connection.close()

def delete_inventory(iid):
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM inventory WHERE id=%s", (iid,))
        connection.commit()
        cursor.close()
        connection.close()
