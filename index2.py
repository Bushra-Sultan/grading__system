import tkinter as tk
from tkinter import messagebox

def calculate_grade():
    marks = Entry_marks.get()

    if marks.strip() == "":
        messagebox.showerror("Error", "Please enter your marks")
        return

    try:
        marks = int(marks)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")
        return

    
    if marks < 0 or marks > 100:
        grade = "Invalid Marks"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    else:
        grade = "Fail"

    messagebox.showinfo("Result", f"Your grade is: {grade}")


root = tk.Tk()
root.title("Grading System")
root.geometry("300x250")


label_title = tk.Label(root, text="Student Grading System", font=("Arial", 12, "bold"))
label_title.pack(pady=10)

label_marks = tk.Label(root, text="Enter Marks:")
label_marks.pack()


Entry_marks = tk.Entry(root)
Entry_marks.pack(pady=5)


btn = tk.Button(root, text="Calculate Grade", command=calculate_grade)
btn.pack(pady=10)

root.mainloop()
