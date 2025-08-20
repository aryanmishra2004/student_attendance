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

def view_student_attendance_window():
    window = Toplevel()
    window.title("View Student Attendance")

    # Desired size
    window_width = 1080
    window_height = 590
    center_window(window, window_width, window_height)

    window.configure(bg='#fefae0')
    window.resizable(False, False)
    
    form_frame = Frame(window, bg='#fefae0')
    form_frame.pack(fill=BOTH, expand=True)

    Label(
        form_frame,
        text="Attendance Records",
        font=('Arial', 18, 'bold'),
        bg='#fefae0'
    ).pack(pady=20)

    # --- Load Attendance Data ---
    try:
        with open("attendance.pkl", "rb") as f:
            attendance = pickle.load(f)   # Expecting dict {Name: "Present"/"Absent"}
    except FileNotFoundError:
        messagebox.showerror("Error", "No attendance data found!")
        return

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

    # Display each student with status
    for name, status in attendance.items():
        color = "green" if status == "Present" else "red"
        Label(
            scroll_frame,
            text=f"{name}: {status}",
            font=("Arial", 14),
            bg='#fefae0',
            fg=color,
            anchor="w"
        ).pack(fill=X, padx=40, pady=5)
