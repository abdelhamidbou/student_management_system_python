from tkinter import *
from tkinter import messagebox
from PIL import ImageTk

# ------------------ Login Function ------------------ #
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == '' or password == '':
        messagebox.showerror('Error', 'Fields cannot be empty', parent=window)
    elif username == 'Abdelhamid' and password == 'admin':
        messagebox.showinfo('Success', 'Welcome!', parent=window)
        window.destroy()
        import main   # make sure main.py is in the same folder
    else:
        messagebox.showerror('Error', 'Invalid username or password', parent=window)

# ------------------ Main Window ------------------ #
window = Tk()
window.title('Student Management System - Login')
window.geometry('1920x980+0+0')
window.resizable(False, False)

# ------------------ Background ------------------ #
background_image = ImageTk.PhotoImage(file='student.jpg')
bg_label = Label(window, image=background_image)
bg_label.place(x=0, y=0)

# ------------------ Login Frame ------------------ #
login_frame = Frame(window, bg='white')
login_frame.place(relx=0.5, rely=0.5, anchor='center')

# ------------------ Logo ------------------ #
logo_image = PhotoImage(file='studentimg.png')
logo_label = Label(login_frame, image=logo_image, bg='white')
logo_label.grid(row=0, column=0, columnspan=2, pady=10)

# ------------------ Username ------------------ #
username_img = PhotoImage(file='user.png')
username_label = Label(
    login_frame,
    image=username_img,
    text='Username',
    compound=LEFT,
    font=('times new roman', 20, 'bold'),
    bg='white'
)
username_label.grid(row=1, column=0, padx=20, pady=10)

username_entry = Entry(login_frame, font=('times new roman', 20, 'bold'), bd=3, fg='DeepSkyBlue')
username_entry.grid(row=1, column=1, padx=20, pady=10)

# ------------------ Password ------------------ #
password_img = PhotoImage(file='paswordimg.png')
password_label = Label(
    login_frame,
    image=password_img,
    text='Password',
    compound=LEFT,
    font=('times new roman', 20, 'bold'),
    bg='white'
)
password_label.grid(row=2, column=0, padx=20, pady=10)

password_entry = Entry(login_frame, font=('times new roman', 20, 'bold'), bd=3, fg='DeepSkyBlue', show='*')
password_entry.grid(row=2, column=1, padx=20, pady=10)

# ------------------ Login Button ------------------ #
login_button = Button(
    login_frame,
    text='Login',
    font=('times new roman', 15, 'bold'),
    width=10,
    cursor='hand2',
    command=login
)
login_button.grid(row=3, column=0, columnspan=2, pady=20)

window.mainloop()
