from tkinter import *
from tkinter import messagebox
import pickle
import ctypes

def center_window(win, width, height):
    """Center the window on screen (ignores Windows taskbar)."""
    user32 = ctypes.windll.user32
    user32.SetProcessDPIAware()
    screen_width = user32.GetSystemMetrics(16)  # usable width
    screen_height = user32.GetSystemMetrics(17) # usable height

    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2) + 50
    win.geometry(f"{width}x{height}+{x}+{y}")

def load_students():
    """Read all student records from student.dat"""
    students = []
    try:
        with open("student.dat", "rb") as f:
            while True:
                try:
                    student = pickle.load(f)
                    students.append(student)
                except EOFError:
                    break
    except FileNotFoundError:
        messagebox.showerror("Error", "No student data found!")
    return students

def view_student_window():
    window = Toplevel()
    window.title("View Student & Mark Attendance")

    # --- Desired Size ---
    window_width = 1080
    window_height = 590
    center_window(window, window_width, window_height)

    window.configure(bg='#fefae0')
    window.resizable(False, False)
    
    form_frame = Frame(window, bg='#fefae0')
    form_frame.pack(fill=BOTH, expand=True)

    # Title
    Label(
        form_frame, 
        text="Student Attendance",
        font=('Arial', 18, 'bold'), 
        bg='#fefae0'
    ).pack(pady=20)

    # --- Load Students ---
    students = load_students()

    attendance_vars = {}

    # Scrollable Frame
    canvas = Canvas(form_frame, bg='#fefae0', highlightthickness=0)
    scrollbar = Scrollbar(form_frame, orient=VERTICAL, command=canvas.yview)
    scroll_frame = Frame(canvas, bg='#fefae0')

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Create checkboxes for each student
    for student in students:
        name = student.get("Name", "Unknown")
        var = IntVar()
        Checkbutton(
            scroll_frame,
            text=f"{name} ({student.get('Mobile','')})",
            variable=var,
            font=("Arial", 14),
            bg='#fefae0',
            anchor="w"
        ).pack(fill=X, padx=40, pady=5)
        attendance_vars[name] = var

    # --- Save Attendance Button ---
    def save_attendance():
        marked_attendance = {name: ("Present" if var.get() == 1 else "Absent") 
                             for name, var in attendance_vars.items()}
        
        with open("attendance.pkl", "wb") as f:
            pickle.dump(marked_attendance, f)

        messagebox.showinfo("Saved", "Attendance has been saved successfully!")

    Button(
        form_frame, 
        text="Save Attendance",
        font=("Arial", 14, "bold"), 
        bg="#90be6d", fg="white",
        command=save_attendance
    ).place(x=450, y=540)
