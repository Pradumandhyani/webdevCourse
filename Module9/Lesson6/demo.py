
from tkinter import *
from tkinter import messagebox

# Create main window
root = Tk()
root.title("Denominations Calculator")
root.geometry("400x400")
root.configure(bg="light grey")

# Function to calculate notes

# amount=5900
# note2000=5900//2000=2
# amount=5900%2000=1900
# note500=amount//500=1900//500=3
# amount=1900%500=400
# note100=400//100=4



def calculator():
    try:
        amount = int(entry.get())

        note2000 = amount // 2000
        amount = amount % 2000

        note500 = amount // 500
        amount = amount % 500

        note100 = amount // 100

        t1.delete(0, END)
        t2.delete(0, END)
        t3.delete(0, END)

        t1.insert(0, note2000)
        t2.insert(0, note500)
        t3.insert(0, note100)

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

# Input amount
Label(root, text="Enter Total Amount", bg="light grey").pack(pady=10)

entry = Entry(root)
entry.pack()

# Calculate button
Button(root, text="Calculate", command=calculator).pack(pady=15)

Label(root, text="Number of Notes", bg="light grey").pack(pady=10)

# 2000 notes
Label(root, text="2000 Notes", bg="light grey").pack()
t1 = Entry(root)
t1.pack()

# 500 notes
Label(root, text="500 Notes", bg="light grey").pack()
t2 = Entry(root)
t2.pack()

# 100 notes
Label(root, text="100 Notes", bg="light grey").pack()
t3 = Entry(root)
t3.pack()

root.mainloop()
