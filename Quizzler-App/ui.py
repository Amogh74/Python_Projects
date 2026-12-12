import textwrap
from tkinter import *
from quiz_brain import QuizBrain


THEME_COLOR = "#375362"
class QuizInterface :
    def __init__(self,quiz_brain:QuizBrain):#We mentioned here that quiz_brain must be of type QuizBrain class from quiz_brain.py
        self.quiz =quiz_brain
        self.window = Tk()
        self.window.title("Quizzerr")
        self.window.config(padx=20,pady=20,bg=THEME_COLOR)

        self.score_label = Label(text="Score =0",fg="white",bg=THEME_COLOR)
        self.score_label.grid(row=0,column=1)

        self.canvas = Canvas(height=250,width=300,bg="White")
        self.question_text =  self.canvas.create_text(150,125,text="Abc",font=("Arial",20,"italic"),fill=THEME_COLOR,width=280)
        self.canvas.grid(column=0,row=1 ,columnspan=2,pady=50)

        Tick = PhotoImage(file="images/true.png")
        Cross = PhotoImage(file="images/false.png")

        self.true_button = Button(image=Tick,bg=THEME_COLOR,command=self.true_pressed)
        self.true_button.grid(row=2 ,column=0,)
        self.false_button = Button(image=Cross,bg=THEME_COLOR,command=self.false_pressed)
        self.false_button.grid(row=2 ,column=1,)

        self.get_next_q()
        self.window.mainloop()

    def get_next_q(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score :{self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text,text=q_text)
        else:
            self.canvas.itemconfig(self.question_text, text = "You Have Reached The End of the quiz.")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")


    def true_pressed(self):
        self.give_feedback(self.quiz.check_answer("True")) #CAN WRITE LIKE THIS OR LIKE BELOW , BOTH WORKS

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000,self.get_next_q)