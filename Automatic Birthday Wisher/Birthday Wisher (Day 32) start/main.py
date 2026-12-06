#SMTP --> Simple Mail Transfer Protocol
# import smtplib
# my_email = "indikaramogh@gmail.com"
# password = oops accidently uploaded real pass here
#
#
# with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
#     connection.starttls()#TLS stands for Transport Layer Security , hence this is called to make our connection secure
#     connection.login(user=my_email,password=password)
#     connection.sendmail(from_addr=my_email,
#                         to_addrs="iamogh940@gmail.com",
#                         msg="Subject:Hello\n\nThis is the Body of the mail"
#     )

# import datetime as dt
#
# now = dt.datetime.now()#Gives exact time now
# year = now.year
# day_of_the_week = now.weekday()#gives number , 0-->Monday
# date_of_birth = dt.datetime(year=2006,month=1,day=7,hour=6)


#TODO: Send a motivational quote via email on current week day (can change to monday afterwards
import datetime as dt
import random
import smtplib

now = dt.datetime.now()
week_day = now.weekday()

my_email = "indikaramogh@gmail.com"
password = "amypltljeswicvgm"

if week_day == 2:
    with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
        with open("quotes.txt") as file:
            quotes = file.readlines()
            random_quote = random.choice(quotes)

        connection.starttls()
        connection.login(user=my_email,password=password)
        connection.sendmail(from_addr=my_email,
                            to_addrs="dragonmobile086@gmail.com",
                            msg=f"Subject:This is What I wanted to send though\n\n{random_quote}"
        )
