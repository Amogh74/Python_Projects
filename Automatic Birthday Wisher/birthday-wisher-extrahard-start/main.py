##################### Extra Hard Starting Project ######################
import datetime as dt
import pandas as pd
import random
import smtplib
my_email = "indikaramogh@gmail.com"
#password =  oops accidently uploaded real pass here
# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv


#-------------------------- import date time and get the variables --------------------------
now = dt.datetime.now()
DAY = now.day
MONTH = now.month
YEAR = now.year

#--------------------------- read the csv and make a dictonary storing all the values -----------------
birth_day_data = pd.read_csv("birthdays.csv")
birth_day_dict = birth_day_data.to_dict(orient="records")

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
letter_format = ["./letter_templates/letter_1.txt","./letter_templates/letter_2.txt","./letter_templates/letter_3.txt"]

for element in birth_day_dict:
    if element["month"] == MONTH and element["day"] == DAY:
        bday_boy_email = element["email"]
        bday_boy_name = element["name"]
        boy_age =str(YEAR - int(element["year"]))
        random_text_format = random.choice(letter_format)
        with open(random_text_format,'r') as file:
            letter = file.read()
        letter_to_send = letter.replace("[NAME]",bday_boy_name).replace("[AGE]",boy_age)

# 4. Send the letter generated in step 3 to that person's email address.

        with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
            connection.starttls()
            connection.login(user=my_email,password=password)
            connection.sendmail(from_addr=my_email,
                                to_addrs=element["email"],
                                msg=f"Subject:Happy BirthDay To You!!\n\n{letter_to_send}"
            )

