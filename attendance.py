from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

days = []
absences = []

def sample_numpy(e):
    output = document.getElementById("output")
    output.innerHTML = ""

    day = document.getElementById("dayoftheweek").value
    absence = document.getElementById("absences").value

    if day == "" or absence == "":
        output.innerHTML = "Please fill in all fields."
        return

    try:
        absence = int(absence)
    except:
        output.innerHTML = "Absences must be a number."
        return

    days.append(day)
    absences.append(absence)

    x = np.array(days)
    y = np.array(absences)

    plt.figure()
    plt.plot(x, y, marker='o')

    plt.title("Attendance Tracker (Absences per Day)")
    plt.xlabel("Days of the Week")
    plt.ylabel("Number of Absences")

    display(plt, target="output")