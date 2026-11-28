import tkinter as tk
from time import strftime

def update_time():
    current_time = strftime('%I:%M:%S %p')
    current_date = strftime('%A, %B %d, %Y')
    
    time_label.config(text=current_time)
    date_label.config(text=current_date)
    
    time_label.after(1000, update_time)

# Initialize window
root = tk.Tk()
root.title("Marry Clock")
root.geometry("550x250")  # 1. Increased frame size (from 420x150)
root.resizable(False, False)
root.configure(bg="black")

# 3. Clock name displayed at top of the frame
title_label = tk.Label(
    root, 
    text="Marry Clock", 
    font=('Arial', 16, 'bold'), 
    background='black', 
    foreground='gold'
)
title_label.pack(pady=(20, 5))

# Main time display
time_label = tk.Label(
    root, 
    font=('Arial', 38, 'bold'), 
    background='black', 
    foreground='cyan'
)
time_label.pack(pady=5)

# 2. Decreased size of bottom date text
date_label = tk.Label(
    root, 
    font=('Arial', 12),  # Smaller font size
    background='black', 
    foreground='lightgray'
)
date_label.pack(pady=(5, 20))

# Start clock
update_time()
root.mainloop()