import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Student Check-In System")
root.geometry("600x400")

main = ttk.Frame(root, padding=20)
main.grid(row=0, column=0, sticky="nsew")

# Student ID
ttk.Label(main, text="Student ID:").grid(row=0, column=0, sticky="w", pady=6)
student_id = ttk.Entry(main, width=30)
student_id.grid(row=0, column=1, pady=6)

# First Name
ttk.Label(main, text="First Name:").grid(row=1, column=0, sticky="w", pady=6)
first_name = ttk.Entry(main, width=30)
first_name.grid(row=1, column=1, pady=6)

# Last Name
ttk.Label(main, text="Last Name:").grid(row=2, column=0, sticky="w", pady=6)
last_name = ttk.Entry(main, width=30)
last_name.grid(row=2, column=1, pady=6)

# Course
ttk.Label(main, text="Course:").grid(row=3, column=0, sticky="w", pady=6)
course = ttk.Combobox(main, values=["BSIT", "BSBA", "BSED", "BSCRIM"], width=27)
course.grid(row=3, column=1, pady=6)

# Year Level
ttk.Label(main, text="Year Level:").grid(row=4, column=0, sticky="w", pady=6)
year_level = ttk.Combobox(main, values=["1st Year", "2nd Year", "3rd Year", "4th Year"], width=27)
year_level.grid(row=4, column=1, pady=6)

# Buttons
btn_frame = ttk.Frame(main)
btn_frame.grid(row=6, column=1, sticky="e", pady=20)

ttk.Button(btn_frame, text="Submit").grid(row=0, column=0, padx=5)
ttk.Button(btn_frame, text="Generate Report").grid(row=0, column=1, padx=5)

root.mainloop()