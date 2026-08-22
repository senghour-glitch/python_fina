from tkinter import *
from tkinter import ttk, messagebox

root = Tk()
root.title("Student Management System")
root.geometry("900x1000")
root.resizable(False, False)

students = []

# ================= Functions =================
def clear():
    txtID.delete(0, END)
    txtName.delete(0, END)
    gender.set("Male")
    txtAge.delete(0, END)

def show_data():
    table.delete(*table.get_children())
    for student in students:
        table.insert("", END, values=student)

def add():
    if txtID.get() == "" or txtName.get() == "" or txtAge.get() == "":
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    student = (
        txtID.get(),
        txtName.get(),
        gender.get(),
        txtAge.get()
    )

    students.append(student)
    show_data()
    clear()
    messagebox.showinfo("Success", "Student Added Successfully!")

def select_data(event):
    selected = table.focus()
    values = table.item(selected, "values")

    if values:
        clear()
        txtID.insert(0, values[0])
        txtName.insert(0, values[1])
        gender.set(values[2])
        txtAge.insert(0, values[3])

def update():
    selected = table.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a student!")
        return

    table.item(selected, values=(
        txtID.get(),
        txtName.get(),
        gender.get(),
        txtAge.get()
    ))

    index = table.index(selected)
    students[index] = (
        txtID.get(),
        txtName.get(),
        gender.get(),
        txtAge.get()
    )

    clear()
    messagebox.showinfo("Success", "Updated Successfully!")

def delete():
    selected = table.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a student!")
        return

    index = table.index(selected)
    table.delete(selected)
    students.pop(index)
    clear()
    messagebox.showinfo("Success", "Deleted Successfully!")

def search():
    keyword = txtSearch.get().lower()

    table.delete(*table.get_children())

    for student in students:
        if keyword in student[1].lower():
            table.insert("", END, values=student)

# ================= Left Frame =================
left = Frame(root, bd=2, relief=RIDGE)
left.place(x=10, y=10, width=280, height=480)

Label(left, text="Student Information", font=("Arial", 16, "bold")).pack(pady=10)

Label(left, text="ID").pack()
txtID = Entry(left)
txtID.pack()

Label(left, text="Name").pack()
txtName = Entry(left)
txtName.pack()

Label(left, text="Gender").pack()
gender = StringVar(value="Male")

Radiobutton(left, text="Male", variable=gender, value="Male").pack()
Radiobutton(left, text="Female", variable=gender, value="Female").pack()

Label(left, text="Age").pack()
txtAge = Entry(left)
txtAge.pack()

Button(left, text="Add", bg="green", fg="white", command=add).pack(fill=X, pady=5)

Button(left, text="Update", bg="blue", fg="white", command=update).pack(fill=X, pady=5)

Button(left, text="Delete", bg="red", fg="white", command=delete).pack(fill=X, pady=5)

Button(left, text="Clear", command=clear).pack(fill=X, pady=5)

# ================= Right Frame =================
right = Frame(root, bd=2, relief=RIDGE)
right.place(x=300, y=10, width=590, height=480)

Label(right, text="Search").pack(anchor=W)

txtSearch = Entry(right)
txtSearch.pack(side=LEFT, padx=5)

Button(right, text="Search", command=search).pack(side=LEFT)

columns = ("ID", "Name", "Gender", "Age")

table = ttk.Treeview(right, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=130)

table.pack(fill=BOTH, expand=True, pady=30)

table.bind("<ButtonRelease-1>", select_data)

root.mainloop()