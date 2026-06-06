import sqlite3


# -----------------------------
# Database Connection
# -----------------------------

def connect_db():

    conn = sqlite3.connect("patients.db")

    return conn



# -----------------------------
# Create Patient Table
# -----------------------------

def create_table():

    conn = connect_db()

    cursor = conn.cursor()


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS patients
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            dob TEXT NOT NULL,
            email TEXT NOT NULL,
            glucose REAL NOT NULL,
            haemoglobin REAL NOT NULL,
            cholesterol REAL NOT NULL,
            remarks TEXT
        )
        """
    )


    conn.commit()

    conn.close()



# -----------------------------
# INSERT DATA (CREATE)
# -----------------------------

def add_patient(
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
):

    conn = connect_db()

    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO patients
        (
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
        )

        VALUES (?,?,?,?,?,?,?)
        """,

        (
            full_name,
            dob,
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )
    )


    conn.commit()

    conn.close()



# -----------------------------
# READ DATA
# -----------------------------

def view_patients():

    conn = connect_db()

    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM patients"
    )


    data = cursor.fetchall()


    conn.close()


    return data




# -----------------------------
# UPDATE DATA
# -----------------------------

def update_patient(
        id,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
):

    conn = connect_db()

    cursor = conn.cursor()


    cursor.execute(
        """
        UPDATE patients

        SET
        glucose=?,
        haemoglobin=?,
        cholesterol=?,
        remarks=?

        WHERE id=?
        """,

        (
            glucose,
            haemoglobin,
            cholesterol,
            remarks,
            id
        )
    )


    conn.commit()

    conn.close()




# -----------------------------
# DELETE DATA
# -----------------------------

def delete_patient(id):

    conn = connect_db()

    cursor = conn.cursor()


    cursor.execute(
        """
        DELETE FROM patients
        WHERE id=?
        """,

        (id,)
    )


    conn.commit()

    conn.close()

