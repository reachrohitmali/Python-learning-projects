import time
ti = time.strftime('%H:%M:%S')
t = int(time.strftime('%H'))
input("enter your name.")
if (t>=0 and t<12):
    print("good morning sir")
elif(t>=12 and t<18):
    print("good afternoon sir")
elif (t>=18 and t<24):
    print("good night sir")

