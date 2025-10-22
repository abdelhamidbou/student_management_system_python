from tkinter import *
import time
import ttkthemes
from tkinter import ttk, messagebox,filedialog
from PIL import ImageTk
import pymysql
import pandas

def export_data():
    url=filedialog.asksaveasfilename(defaultextension='.csv')
    indexing=StudentTable.get_children()
    newlist=[]
    for index in indexing:
        content=StudentTable.item(index)
        datalist=content['values']
        newlist.append(datalist)
    table=pandas.DataFrame(newlist,columns=['id','name','phone','email','adress','gender','dob','date','time'])
    table.to_csv(url,index=False)
    messagebox.showinfo('succes','data saves succesfully')




def update_student():
    def update_data():
        current_date = time.strftime('%d/%m/%Y')
        current_time = time.strftime('%H:%M:%S')
        query='update student set name = %s , mobile = %s ,email = %s , address = %s , gender =%s , dob = %s , added_date = %s , added_time =%s where id = %s '
        mycursor.execute(query,(nameEntry.get(),emailentry.get(),phoneEntry.get(),adressEntry.get(),genderEntry.get(),DOBEntry.get(),current_date,current_time,idEntry.get()))
        con.commit()
        messagebox.showinfo('succes',f'id {idEntry.get()}is modified succesfuly')
        update_window.destroy()

    update_window = Toplevel()
    update_window.resizable(False,False)
    update_window.title("update Student")
    update_window.geometry("650x650+600+150")
    update_window.resizable(False, False)
    update_window.grab_set()

    # ID
    idLabel = Label(update_window, text='Id', font=('times new roman', 20, 'bold'))
    idLabel.grid(row=0, column=0, padx=30, pady=15,sticky=W)
    idEntry = Entry(update_window, font=('roman', 15, 'bold'), width=24)
    idEntry.grid(row=0, column=1, pady=15, padx=10)

    # Name
    nameLabel = Label(update_window, text='Name', font=('times new roman', 20, 'bold'))
    nameLabel.grid(row=1, column=0, padx=30, pady=15,sticky=W)
    nameEntry = Entry(update_window, font=('roman', 15, 'bold'), width=24)
    nameEntry.grid(row=1, column=1, pady=15, padx=10)
    
    #phone
    phoneLabel = Label(update_window, text='phonenumber', font=('times new roman', 20, 'bold'))
    phoneLabel.grid(row=2, column=0, padx=30, pady=15,sticky=W)
    phoneEntry = Entry(update_window, font=('roman', 15, 'bold'), width=24)
    phoneEntry.grid(row=2, column=1, pady=15, padx=10)

    #email
    emailLabel = Label(update_window, text='email', font=('times new roman', 20, 'bold'))
    emailLabel.grid(row=3, column=0, padx=30, pady=15,sticky=W)
    emailentry = Entry(update_window, font=('roman', 15, 'bold'), width=24)
    emailentry.grid(row=3, column=1, pady=15, padx=10)

    #adress
    adressLabel = Label(update_window, text='adress', font=('times new roman', 20, 'bold'))
    adressLabel.grid(row=4, column=0, padx=30, pady=15,sticky=W)
    adressEntry = Entry(update_window, font=('roman', 15, 'bold'), width=24)
    adressEntry.grid(row=4, column=1, pady=15, padx=10)

    #gender
    genderLabel = Label(update_window, text='gender', font=('times new roman', 20, 'bold'))
    genderLabel.grid(row=5, column=0, padx=30, pady=15,sticky=W)
    genderEntry = Entry(update_window, font=('roman', 15, 'bold'), width=24)
    genderEntry.grid(row=5, column=1, pady=15, padx=10)

    #D.O.B
    DOBLabel = Label(update_window, text='D.O.B', font=('times new roman', 20, 'bold'))
    DOBLabel.grid(row=6, column=0, padx=30, pady=15,sticky=W)
    DOBEntry = Entry(update_window, font=('roman', 15, 'bold'), width=24)
    DOBEntry.grid(row=6, column=1, pady=15, padx=10)

    update_student_button=ttk.Button(update_window,text='update student',command=update_data)
    update_student_button.grid(row=7,columnspan=2,pady=15)


    indexing=StudentTable.focus()
    content=StudentTable.item(indexing)
    listdata=content['values']
    idEntry.insert(0,listdata[0])
    nameEntry.insert(0,listdata[1])
    phoneEntry.insert(0,listdata[2])
    emailentry.insert(0,listdata[3])
    adressEntry.insert(0,listdata[4])
    genderEntry.insert(0,listdata[5])
    DOBEntry.insert(0,listdata[6])

    


def show_student():
    query='select * from student'
    mycursor.execute(query)
    fetched_data=mycursor.fetchall()
    StudentTable.delete(*StudentTable.get_children())
    for data in fetched_data:
        StudentTable.insert('',END,values=data)
def delete_student():
    indexing=StudentTable.focus()
    print(indexing)
    content=StudentTable.item(indexing)
    content_id=content['values'][0]
    query='delete from student where id=%s'
    mycursor.execute(query,(content_id,))
    con.commit()
    messagebox.showinfo('delete',f'id {content_id} is deleted')
    query='select * from student'
    mycursor.execute(query)
    fetched_data=mycursor.fetchall()
    StudentTable.delete(*StudentTable.get_children())
    for data in fetched_data:
        StudentTable.insert('',END,values=data)

def search_student():

    search_window = Toplevel()
    search_window.resizable(False,False)
    search_window.title("search Student")
    search_window.geometry("650x650+600+150")
    search_window.resizable(False, False)
    search_window.grab_set()

    # ID
    idLabel = Label(search_window, text='Id', font=('times new roman', 20, 'bold'))
    idLabel.grid(row=0, column=0, padx=30, pady=15,sticky=W)
    idEntry = Entry(search_window, font=('roman', 15, 'bold'), width=24)
    idEntry.grid(row=0, column=1, pady=15, padx=10)

    # Name
    nameLabel = Label(search_window, text='Name', font=('times new roman', 20, 'bold'))
    nameLabel.grid(row=1, column=0, padx=30, pady=15,sticky=W)
    nameEntry = Entry(search_window, font=('roman', 15, 'bold'), width=24)
    nameEntry.grid(row=1, column=1, pady=15, padx=10)
    
    #phone
    phoneLabel = Label(search_window, text='phonenumber', font=('times new roman', 20, 'bold'))
    phoneLabel.grid(row=2, column=0, padx=30, pady=15,sticky=W)
    phoneEntry = Entry(search_window, font=('roman', 15, 'bold'), width=24)
    phoneEntry.grid(row=2, column=1, pady=15, padx=10)

    #email
    emailLabel = Label(search_window, text='email', font=('times new roman', 20, 'bold'))
    emailLabel.grid(row=3, column=0, padx=30, pady=15,sticky=W)
    emailentry = Entry(search_window, font=('roman', 15, 'bold'), width=24)
    emailentry.grid(row=3, column=1, pady=15, padx=10)

    #adress
    adressLabel = Label(search_window, text='adress', font=('times new roman', 20, 'bold'))
    adressLabel.grid(row=4, column=0, padx=30, pady=15,sticky=W)
    adressEntry = Entry(search_window, font=('roman', 15, 'bold'), width=24)
    adressEntry.grid(row=4, column=1, pady=15, padx=10)

    #gender
    genderLabel = Label(search_window, text='gender', font=('times new roman', 20, 'bold'))
    genderLabel.grid(row=5, column=0, padx=30, pady=15,sticky=W)
    genderEntry = Entry(search_window, font=('roman', 15, 'bold'), width=24)
    genderEntry.grid(row=5, column=1, pady=15, padx=10)

    #D.O.B
    DOBLabel = Label(search_window, text='D.O.B', font=('times new roman', 20, 'bold'))
    DOBLabel.grid(row=6, column=0, padx=30, pady=15,sticky=W)
    DOBEntry = Entry(search_window, font=('roman', 15, 'bold'), width=24)
    DOBEntry.grid(row=6, column=1, pady=15, padx=10)
    def search_data():
        query='select * from student where id=%s or name = %s or mobile = %s or email = %s or address = %s or gender =%s or dob = %s '
        mycursor.execute(query,(idEntry.get(),nameEntry.get(),emailentry.get(),phoneEntry.get(),adressEntry.get(),genderEntry.get(),DOBEntry.get()))
        StudentTable.delete(*StudentTable.get_children())
        fetched_data=mycursor.fetchall()
        for data in fetched_data:
            StudentTable.insert('',END,values=data)
    search_student_button=ttk.Button(search_window,text='search student',command=search_data)
    search_student_button.grid(row=7,columnspan=2,pady=15)

    
# ------------------ Add Student Window ------------------ #
def add_student():
    def add_data():
        current_date = time.strftime('%d/%m/%Y')
        current_time = time.strftime('%H:%M:%S')
        try:
            if idEntry.get()=='' or nameEntry.get()=='' or phoneEntry.get()=='' or emailentry.get()=='' or adressEntry.get()=='' or genderEntry.get()=='' or DOBEntry.get()=='':
                 messagebox.showerror('error','all field are requered',parent=add_window)
            else:
                query='insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s)'
                mycursor.execute(query,(idEntry.get(),nameEntry.get(),phoneEntry.get(),emailentry.get(),adressEntry.get(),
                genderEntry.get(),DOBEntry.get(),current_date,current_time))
                con.commit()
                result=messagebox.askyesno('confirm','data entred succesfully. do you want to clean the form')
                if result:
                    idEntry.delete(0,END)
                    nameEntry.delete(0,END)
                    phoneEntry.delete(0,END)
                    emailentry.delete(0,END)
                    adressEntry.delete(0,END)
                    genderEntry.delete(0,END)
                    DOBEntry.delete(0,END)
                query='select * from student'
                mycursor.execute(query)
                fetcheddata=mycursor.fetchall()
                StudentTable.delete(*StudentTable.get_children())
                for data in fetcheddata:
                    datalist=list(data)
                    StudentTable.insert('',END,values=datalist)
        except:
            messagebox.showerror('eror','id cannot be repeated',parent=add_window)  
            return      

    add_window = Toplevel()
    add_window.resizable(False,False)
    add_window.title("Add Student")
    add_window.geometry("650x650+600+150")
    add_window.resizable(False, False)
    add_window.grab_set()

    # ID
    idLabel = Label(add_window, text='Id', font=('times new roman', 20, 'bold'))
    idLabel.grid(row=0, column=0, padx=30, pady=15,sticky=W)
    idEntry = Entry(add_window, font=('roman', 15, 'bold'), width=24)
    idEntry.grid(row=0, column=1, pady=15, padx=10)

    # Name
    nameLabel = Label(add_window, text='Name', font=('times new roman', 20, 'bold'))
    nameLabel.grid(row=1, column=0, padx=30, pady=15,sticky=W)
    nameEntry = Entry(add_window, font=('roman', 15, 'bold'), width=24)
    nameEntry.grid(row=1, column=1, pady=15, padx=10)
    
    #phone
    phoneLabel = Label(add_window, text='phonenumber', font=('times new roman', 20, 'bold'))
    phoneLabel.grid(row=2, column=0, padx=30, pady=15,sticky=W)
    phoneEntry = Entry(add_window, font=('roman', 15, 'bold'), width=24)
    phoneEntry.grid(row=2, column=1, pady=15, padx=10)

    #email
    emailLabel = Label(add_window, text='email', font=('times new roman', 20, 'bold'))
    emailLabel.grid(row=3, column=0, padx=30, pady=15,sticky=W)
    emailentry = Entry(add_window, font=('roman', 15, 'bold'), width=24)
    emailentry.grid(row=3, column=1, pady=15, padx=10)

    #adress
    adressLabel = Label(add_window, text='adress', font=('times new roman', 20, 'bold'))
    adressLabel.grid(row=4, column=0, padx=30, pady=15,sticky=W)
    adressEntry = Entry(add_window, font=('roman', 15, 'bold'), width=24)
    adressEntry.grid(row=4, column=1, pady=15, padx=10)

    #gender
    genderLabel = Label(add_window, text='gender', font=('times new roman', 20, 'bold'))
    genderLabel.grid(row=5, column=0, padx=30, pady=15,sticky=W)
    genderEntry = Entry(add_window, font=('roman', 15, 'bold'), width=24)
    genderEntry.grid(row=5, column=1, pady=15, padx=10)

    #D.O.B
    DOBLabel = Label(add_window, text='D.O.B', font=('times new roman', 20, 'bold'))
    DOBLabel.grid(row=6, column=0, padx=30, pady=15,sticky=W)
    DOBEntry = Entry(add_window, font=('roman', 15, 'bold'), width=24)
    DOBEntry.grid(row=6, column=1, pady=15, padx=10)
    add_student_button=ttk.Button(add_window,text='add_student',command=add_data)
    add_student_button.grid(row=7,columnspan=2,pady=15)
    

# ------------------ Connect Database ------------------ #
def connect_database():
    def connect():
        global mycursor,con
        try:
            con = pymysql.connect(
                host=host_entry.get(),
                user=user_entry.get(),
                password=pass_entry.get(),
                database='student_management_systeme'

            )
            mycursor = con.cursor()
            messagebox.showinfo('Success', 'Connected Successfully', parent=connect_window)
            connect_window.destroy()
            addstudent_button.config(state=NORMAL)
            searchstudent_button.config(state=NORMAL)
            updatestudent_button.config(state=NORMAL)
            deletestudent_button.config(state=NORMAL)
            showstudent_button.config(state=NORMAL)
            exportdata_button.config(state=NORMAL)
            exit_button.config(state=NORMAL)

        except Exception as e:
            messagebox.showerror('Error', f'Invalid Info\n{e}', parent=connect_window)

    connect_window = Toplevel()
    connect_window.grab_set()
    connect_window.geometry('700x450+900+300')
    connect_window.title('Connect Database')
    connect_window.resizable(0, 0)

    host_label = Label(connect_window, text='Host Name', font=('arial', 20, 'bold'))
    host_label.grid(row=0, column=0, padx=20, pady=40)
    host_entry = Entry(connect_window, font=('times new roman', 20, 'bold'), bd=2)
    host_entry.grid(row=0, column=1, padx=20, pady=40)

    user_label = Label(connect_window, text='User Name', font=('arial', 20, 'bold'))
    user_label.grid(row=1, column=0, padx=20, pady=20)
    user_entry = Entry(connect_window, font=('times new roman', 20, 'bold'), bd=2)
    user_entry.grid(row=1, column=1, padx=20, pady=20)

    pass_label = Label(connect_window, text='Password', font=('arial', 20, 'bold'))
    pass_label.grid(row=2, column=0, padx=20, pady=20)
    pass_entry = Entry(connect_window, font=('times new roman', 20, 'bold'), bd=2, show='*')
    pass_entry.grid(row=2, column=1, padx=20, pady=20)

    connect_button = ttk.Button(connect_window, text='Connect', command=connect)
    connect_button.grid(row=3, columnspan=2, pady=40)

# ------------------ Clock Function ------------------ #
def clock():
    date = time.strftime('%d/%m/%Y')
    current_time = time.strftime('%H:%M:%S')
    datetimelabel.config(text=f'Date: {date}\nTime: {current_time}')
    datetimelabel.after(1000, clock)

# ------------------ Main Window ------------------ #
main = ttkthemes.ThemedTk()
main.get_themes()
main.set_theme('radiance')
main.geometry('1920x980+0+0')
main.resizable(False, False)
main.title('Main Page - Student Management System')

# ------------------ Top Section ------------------ #
datetimelabel = Label(main, font=('times new roman', 20, 'bold'))
datetimelabel.place(x=20, y=30)
clock()

firsttext = Label(main, text='Student Management System', font=('times new roman', 40, 'bold'))
firsttext.place(x=500, y=40)

connect_button = ttk.Button(main, text='Connect Database', command=connect_database)
connect_button.place(x=1650, y=40)

# ------------------ Left Frame ------------------ #
leftframe = Frame(main)
leftframe.place(x=40, y=150, height=800, width=400)

left_image = PhotoImage(file='graduates.png')
left_label = Label(leftframe, image=left_image)
left_label.grid(row=0, column=0, pady=20)

# Sidebar Buttons
addstudent_button = ttk.Button(leftframe, text='Add Student', width=25, state=DISABLED, command=add_student)
addstudent_button.grid(row=1, column=0, pady=25)

searchstudent_button = ttk.Button(leftframe, text='Search Student', width=25, state=DISABLED,command=search_student)
searchstudent_button.grid(row=2, column=0, pady=25)

updatestudent_button = ttk.Button(leftframe, text='Update Student', width=25, state=DISABLED,command=update_student)
updatestudent_button.grid(row=3, column=0, pady=25)

deletestudent_button = ttk.Button(leftframe, text='Delete Student', width=25, state=DISABLED,command=delete_student)
deletestudent_button.grid(row=4, column=0, pady=25)

showstudent_button = ttk.Button(leftframe, text='Show Student', width=25, state=DISABLED,command=show_student)
showstudent_button.grid(row=5, column=0, pady=25)

exportdata_button = ttk.Button(leftframe, text='Export Data', width=25, state=DISABLED,command=export_data)
exportdata_button.grid(row=6, column=0, pady=25)

exit_button = ttk.Button(leftframe, text='Exit', width=25, command=main.destroy)
exit_button.grid(row=7, column=0, pady=25)

# ------------------ Right Frame (Table) ------------------ #
rightframe = Frame(main)
rightframe.place(x=650, y=150, height=820, width=1250)

scrollBarX = Scrollbar(rightframe, orient=HORIZONTAL)
scrollBarY = Scrollbar(rightframe, orient=VERTICAL)

StudentTable = ttk.Treeview(
    rightframe,
    columns=('id', 'name', 'mobile', 'email', 'address', 'gender', 'dob', 'added_date', 'added_time'),
    xscrollcommand=scrollBarX.set,
    yscrollcommand=scrollBarY.set
)

scrollBarX.config(command=StudentTable.xview)
scrollBarY.config(command=StudentTable.yview)
scrollBarX.pack(side=BOTTOM, fill=X)
scrollBarY.pack(side=RIGHT, fill=Y)
StudentTable.pack(fill=BOTH, expand=1)

# Headings
StudentTable.heading('id', text='ID')
StudentTable.heading('name', text='Name')
StudentTable.heading('mobile', text='Mobile Num')
StudentTable.heading('email', text='Email')
StudentTable.heading('address', text='Address')
StudentTable.heading('gender', text='Gender')
StudentTable.heading('dob', text='D.O.B')
StudentTable.heading('added_date', text='Added Date')
StudentTable.heading('added_time', text='Added Time')

StudentTable.config(show='headings')

main.mainloop()
