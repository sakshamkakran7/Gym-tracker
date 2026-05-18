import streamlit as st
import os

# App Title & Styling
st.set_page_config(page_title="Gym Volume Tracker", page_icon="🏋️‍♂️", layout="centered")
st.title("🏋️‍♂️ Gym Workout & Volume Tracker")
st.markdown("Track your progressive overload and maximize muscle growth.")
st.divider()

# Sidebar for inputs
st.sidebar.header("Log Your Exercise")
exercise = st.sidebar.text_input("Exercise Name", placeholder="e.g., Bench Press")
weight = st.sidebar.number_input("Weight (kg)", min_value=0.0, step=2.5)
sets = st.sidebar.number_input("Sets", min_value=0, step=1)
reps = st.sidebar.number_input("Reps", min_value=0, step=1)

# Calculate volume automatically
total_volume = weight * sets * reps

# Display the calculation live on the screen
st.metric(label="Total Volume for this Exercise", value=f"{total_volume} kg")

# Button to save the data
if st.sidebar.button("Save Workout"):
    if exercise:
        with open("workout_history.txt", "a") as file:
            file.write(f"Exercise: {exercise} | Volume: {total_volume}kg\n")
        st.success(f"Successfully logged {exercise}!")
    else:
        st.error("Please enter an exercise name first.")

# Show history on the website
st.subheader("📝 Past Workout Logs")
if os.path.exists("workout_history.txt"):
    with open("workout_history.txt", "r") as file:
        logs = file.readlines()
        for log in logs[-5:]: # Shows the last 5 entries
            st.text(log.strip())
else:
    st.info("No workouts logged yet. Start typing in the sidebar!")