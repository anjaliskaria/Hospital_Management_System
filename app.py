import streamlit as st

st.set_page_config(page_title="Hospital Management System")

st.sidebar.title("HOSPITAL MANAGEMENT SYSTEM")

page = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "Patient",
        "Doctor",
        "Appointment",
        "Billing",
        "Analytics"
    ]
)

# HOME PAGE
if page == "Home":

    st.title("🏥 Hospital Management System")

    st.write("Welcome to the Dashboard")

# PATIENT PAGE
elif page == "Patient":

    import pages.patient

# DOCTOR PAGE
elif page == "Doctor":

    import pages.doctor

# APPOINTMENT PAGE
elif page == "Appointment":

    import pages.appointment

# BILLING PAGE
elif page == "Billing":

    import pages.billing

# ANALYTICS PAGE
elif page == "Analytics":

    import pages.analytics