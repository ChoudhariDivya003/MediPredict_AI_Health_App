import streamlit as st
import pandas as pd
import joblib
import re
from datetime import date
import plotly.express as px

from database import (
    create_table,
    add_patient,
    view_patients,
    update_patient,
    delete_patient
)


# Load ML Model
model = joblib.load("health_model.pkl")


# Create database table
create_table()



# --------------------------
# Email Validation
# --------------------------

def check_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)



# --------------------------
# AI Prediction Function
# --------------------------

def predict_health(
        glucose,
        haemoglobin,
        cholesterol
):

    result = model.predict(
        [[
            glucose,
            haemoglobin,
            cholesterol
        ]]
    )

    return result[0]




# Streamlit UI

st.set_page_config(
    page_title="MediPredict AI",
    page_icon="🏥",
    layout="wide"
)


st.title("🏥 MediPredict AI Health Prediction System")


menu = st.sidebar.selectbox(
    "Menu",
    [
        "Add Patient",
        "View Patients",
        "Update Patient",
        "Delete Patient",
        "Health Analytics"
    ]
)



# ===========================
# ADD PATIENT
# ===========================

if menu == "Add Patient":


    st.subheader("➕ Add Patient Record")


    name = st.text_input(
        "Full Name"
    )


    dob = st.date_input(
        "Date Of Birth"
    )


    email = st.text_input(
        "Email Address"
    )


    glucose = st.number_input(
        "Glucose",
        min_value=0.0
    )


    haemoglobin = st.number_input(
        "Haemoglobin",
        min_value=0.0
    )


    cholesterol = st.number_input(
        "Cholesterol",
        min_value=0.0
    )



    if st.button("Predict & Save"):


        if name == "":
            st.error("Name cannot be empty")


        elif dob > date.today():

            st.error(
                "DOB cannot be future date"
            )


        elif not check_email(email):

            st.error(
                "Invalid Email Format"
            )


        else:

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )


            add_patient(
                name,
                dob,
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )


            st.success(
                "Patient Added Successfully"
            )


            st.info(
                f"AI Prediction : {remarks}"
            )





# ===========================
# VIEW PATIENTS
# ===========================

elif menu == "View Patients":


    st.subheader(
        "📋 Patient Records"
    )


    data = view_patients()


    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "AI Remarks"
        ]
    )


    st.dataframe(df)






# ===========================
# UPDATE PATIENT
# ===========================

elif menu == "Update Patient":


    st.subheader(
        "✏️ Update Patient"
    )


    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1
    )


    glucose = st.number_input(
        "New Glucose"
    )


    haemoglobin = st.number_input(
        "New Haemoglobin"
    )


    cholesterol = st.number_input(
        "New Cholesterol"
    )


    if st.button("Update"):


        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )


        update_patient(
            patient_id,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )


        st.success(
            "Record Updated Successfully"
        )






# ===========================
# DELETE PATIENT
# ===========================

elif menu == "Delete Patient":


    st.subheader(
        "🗑 Delete Patient"
    )


    patient_id = st.number_input(
        "Patient ID",
        min_value=1
    )


    if st.button(
        "Delete"
    ):


        delete_patient(
            patient_id
        )


        st.success(
            "Record Deleted Successfully"
        )

# ===========================
# HEALTH ANALYTICS
# ===========================

elif menu == "Health Analytics":

    st.subheader(
        "📊 Health Analytics Dashboard"
    )


    data = view_patients()


    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "AI Remarks"
        ]
    )


    if df.empty:

        st.warning(
            "No patient records available"
        )


    else:


        total = len(df)


        healthy = len(
            df[
                df["AI Remarks"]
                ==
                "Healthy"
            ]
        )


        risk = len(
            df[
                df["AI Remarks"]
                !=
                "Healthy"
            ]
        )



        col1, col2, col3 = st.columns(3)


        col1.metric(
            "Total Patients",
            total
        )


        col2.metric(
            "Healthy",
            healthy
        )


        col3.metric(
            "Risk Patients",
            risk
        )



        st.write(
            "### Health Risk Distribution"
        )


        fig = px.pie(
            df,
            names="AI Remarks"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )



        st.write(
            "### Cholesterol Analysis"
        )


        fig2 = px.bar(
            df,
            x="Name",
            y="Cholesterol"
        )


        st.plotly_chart(
            fig2,
            use_container_width=True
        )