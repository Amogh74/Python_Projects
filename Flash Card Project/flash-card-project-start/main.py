import pandas as pd
from tkinter import *
import random
BACKGROUND_COLOR = "#B1DDC6"
window = Tk()
window.title("Flash Cards")
window.config(bg=BACKGROUND_COLOR,pady=50,padx=50)

#-----------------ALL PHOTOIMAGES-------------------------
card_front = PhotoImage(file="./images/card_front.png")
card_back = PhotoImage(file="./images/card_back.png")
correct_image = PhotoImage(file="./images/right.png")
wrong_image = PhotoImage(file="./images/wrong.png")

#---------------------Canvas------------------------------
canvas = Canvas(width=800,height=526,bg=BACKGROUND_COLOR,highlightthickness=0)
card_image = canvas.create_image(400,263,image=card_front)
card_title = canvas.create_text(400,150,text="",font=("Ariel",40,"italic"))
card_word = canvas.create_text(400,263,text="",font=("Ariel",60,"bold"))
canvas.grid(column=0,row=0,columnspan=2)

to_learn = {}
try:
    data = pd.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pd.read_csv("./data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")
#------------------------ Known Words -----------------------
def is_known():
    to_learn.remove(current_card)
    data = pd.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv",index=False)#doesnt add 0,1,2,3 index , only adds French and English column
    next_card()
#----------------------------- Switch Flash Card --------------------
def flip_card():
    canvas.itemconfig(card_image,image=card_back)
    canvas.itemconfig(card_title,text="English",fill="white")
    canvas.itemconfig(card_word,text=current_card["English"],fill = "white")
#-------------------------- Create New Flash Cards ----------------------------
flip_timer =window.after(3000, func=flip_card)
current_card = {}
def next_card():
    global current_card,flip_timer
    window.after_cancel(flip_timer)
    current_card =random.choice(to_learn)
    canvas.itemconfig(card_title,text = "French",fill="black")
    canvas.itemconfig(card_word,text=f"{current_card["French"]}",fill="black")
    canvas.itemconfig(card_image , image=card_front)
    flip_timer = window.after(3000, func=flip_card)
next_card()
#------------------------- Buttons ----------------------------


correct_button = Button(image=correct_image,highlightthickness=0,bg=BACKGROUND_COLOR,command=is_known)
correct_button.grid(column=0,row=2)

wrong_button = Button(image=wrong_image,highlightthickness=0,bg=BACKGROUND_COLOR,command=next_card)
wrong_button.grid(column=1,row=2)

window.mainloop()