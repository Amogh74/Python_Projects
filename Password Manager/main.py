import pyperclip
from tkinter import *
from tkinter import messagebox
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
from random import choice, randint, shuffle

def generate_pass():
    password_entry.delete(0,END)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]
    # for char in range(nr_letters):
    #   password_list.append(random.choice(letters))

    # for char in range(nr_symbols):
    #   password_list += random.choice(symbols)
    #
    # for char in range(nr_numbers):
    #   password_list += random.choice(numbers)
    password_list = password_letters + password_numbers +password_symbols
    shuffle(password_list)

    #join() method
    password = "".join(password_list)
    # for char in password_list:
    #   password += char
    password_entry.insert(0,f"{password}")
    pyperclip.copy(password)#Whenever you click generate this command automatically does ctrl+c on the new generated pass , u can just ctrl+v in any website
# ---------------------------- SAVE PASSWORD ------------------------------- #
def reset_Entries():
    website_entry.delete(0,END)
    password_entry.delete(0,END)

def add_txt():
    website = website_entry.get()
    password = password_entry.get()
    email = email_entry.get()
    if len(website) == 0 or len(password) == 0 or len(email) == 0:
        messagebox.showinfo(title="Error", message="Please Do not Leave Any Fields Empty!!")
    else:
        is_ok = messagebox.askokcancel(title=website ,message=f"These are the details entered:\nEmail:{email}\nPassword:{password}\nIs it Ok to SAVE?")
        if is_ok:
            with open("Data.txt", 'a') as file:
                file.write(f"{website} | {password} | {email}\n")
    reset_Entries()


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx= 50,pady=50)
lock_image = PhotoImage(file ="logo.png")
canvas = Canvas(width=200,height=200)
canvas.create_image(100,100,image = lock_image)
canvas.grid(column=1,row=0)

#Labels
website_label =Label(text="Website:")
website_label.grid(row=1,column=0)
email_label =Label(text="Email/username:")
email_label.grid(row=2,column=0)
password_label =Label(text="Password:")
password_label.grid(row=3,column=0)

#Entries
website_entry = Entry(width=35)
website_entry.grid(row= 1 ,column= 1,columnspan=2)
#
website_entry.focus()
email_entry = Entry(width=35)
email_entry.grid(row= 2,column= 1,columnspan=2)
#
email_entry.insert(0,"indikaramogh@gmail.com")#0 means that string is added at the starting of the text box, we can use END to add string after something is written
password_entry = Entry(width=25)
password_entry.grid(row=3,column=1)

#Buttons
generate_password_button = Button(text="Generate Password",command=generate_pass)
generate_password_button.grid(row=3,column=2,columnspan=2)
add_button = Button(text="Add",width=36,command=add_txt)
add_button.grid(row=4,column=1,columnspan=2)


window.mainloop()

