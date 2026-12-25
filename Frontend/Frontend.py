
from tkinter import *
from tkinter import messagebox
from tkcalendar import Calendar
from datetime import datetime
import os
import sys
import matplotlib.pyplot as plt

sys.path.insert(0, "../Backend/Classes")

from DatabaseHandler import DatabaseHandler


root = Tk()
root.geometry("800x800")
root.title("Gym Attendance Tracker")

current_date = datetime.now()

cal = Calendar(
    root,
    selectmode="day",
    year=current_date.year,
    month=current_date.month,
    day=current_date.day,
    maxdate=current_date,
    showothermonthdays=False,
    date_pattern="yyyy-mm-dd"
)

cal.pack(pady=20)

os.makedirs("../Backend/Data", exist_ok=True)  # creează folderul dacă lipsește
db = DatabaseHandler("../Backend/Data/Database.sqlite")
db.CreateTable()


def insert():
    selected_date = cal.get_date()

    inserted = db.InsertDate(selected_date)

    if inserted:
        messagebox.showinfo(
            "Succes",
            f"Data {selected_date} a fost salvată!"
        )
    else:
        messagebox.showwarning(
            "Atenție",
            f"Data {selected_date} există deja în baza de date!"
        )



def show_attendance():
    dates = db.GetAllDates()

    attendance_window = Toplevel(root)
    attendance_window.title("Gym Attendance")
    attendance_window.geometry("400x500")
    attendance_window.resizable(True, True)

    if not dates:
        Label(
            attendance_window,
            text="Nu există înregistrări.",
            font=("Arial", 12)
        ).pack(pady=20)
        return

    Label(
        attendance_window,
        text="Istoric prezențe la sală",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    listbox = Listbox(
        attendance_window,
        font=("Arial", 12),
        width=35,
        height=20
    )

    listbox.pack(padx=20, pady=10, fill=BOTH, expand=True)

    for date in dates:
        listbox.insert(END, date[0])


Bt = Button(
    root,
    text="Salvează data",
    activebackground="green",
    command=insert
)
Bt.pack(padx=20, pady=20)

Bt2 = Button(
    root,
    text="Vezi prezențele",
    command=show_attendance
)
Bt2.pack(padx=20, pady=20)





def show_graph():
    data = db.GetMonthlyAttendance()

    if not data:
        messagebox.showinfo(
            "Info",
            "Nu există suficiente date pentru grafic."
        )
        return

    months = [row[0] for row in data]
    attendance = [row[1] for row in data]

    plt.figure(figsize=(10, 5))

    plt.bar(months, attendance, color="steelblue")

    plt.title("Gym Attendance - Monthly Statistics")
    plt.xlabel("Luna")
    plt.ylabel("Număr de prezențe")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()

Bt3 = Button(
    root,
    text="Vezi statistici",
    command=show_graph
)
Bt3.pack(padx=20, pady=20)


root.mainloop()
db.CloseDb()
