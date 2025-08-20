import tkinter as tk
import ctypes
from add_student import add_student_window
from view_student import view_student_window
from view_student_attendance import view_student_attendance_window

def center_window(win, width, height):
    # Get screen size excluding taskbar (Windows only)
    user32 = ctypes.windll.user32
    user32.SetProcessDPIAware()  # for high DPI screens
    screen_width = user32.GetSystemMetrics(16)  # SM_CXFULLSCREEN (usable width)
    screen_height = user32.GetSystemMetrics(17) # SM_CYFULLSCREEN (usable height)

    # Get taskbar-aware center
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    win.geometry(f"{width}x{height}+{x}+{y}")

m = tk.Tk()
m.title("Student Attendance")

# Window size
window_width = 1080
window_height = 600

# Center skipping taskbar
center_window(m, window_width, window_height)

m.resizable(False, False)
m.configure(bg='#fefae0')

# --- Menu Bar ---
menu_bar = tk.Menu(m)
menu_bar.add_command(label="➕ New Student", command=add_student_window)
menu_bar.add_command(label="📋 View Student", command=view_student_window)
menu_bar.add_command(label="📋 View Student attendance", command=view_student_attendance_window)
m.config(menu=menu_bar)

m.mainloop()
