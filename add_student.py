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
    y = (screen_height // 2) - (height // 2)+50
    win.geometry(f"{width}x{height}+{x}+{y}")

def add_student_window():
    window = Toplevel()
    window.title("Add Student")

    # --- Desired size ---
    window_width = 1080
    window_height = 590

    # Center the window
    center_window(window, window_width, window_height)

    window.configure(bg='#fefae0')
    window.resizable(False, False)

    # Create a fresh frame inside the Toplevel window
    form_frame = Frame(window, bg='#fefae0')
    form_frame.pack(fill=BOTH, expand=True)

    Label(form_frame, text="Name", font=('Arial', 14), bg='#fefae0').place(x=10, y=10)
    entry = Entry(form_frame, font=('Arial', 14))
    entry.place(x=80, y=10, width=180, height=30)

    Label(form_frame, text="Mobile", font=('Arial', 14), bg='#fefae0').place(x=10, y=80)
    entry2 = Entry(form_frame, font=('Arial', 14))
    entry2.place(x=80, y=80, width=180, height=30)

    def add_student():
        name = entry.get().strip()
        mobile = entry2.get().strip()
        if not name or not mobile:
            messagebox.showwarning("Input Error", "Please fill in all fields.")
            return
        with open("student.dat", "ab") as f:
            pickle.dump({'Name': name, 'Mobile': mobile}, f)
        entry.delete(0, END)
        entry2.delete(0, END)
        messagebox.showinfo("Attendance", f"Attendance for {name} saved successfully!")

    Button(form_frame, text="Save", font=('Arial', 14), bg='#fefae0', command=add_student).place(x=100, y=150)
