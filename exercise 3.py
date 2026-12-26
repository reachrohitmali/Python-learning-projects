username = input("What's Your Name? ")
print("WELLCOME TO MINI KBC", username)


#lists
question = ["what come after 1", "what help plane to fly", "who run gada electroncs", "what is your name"]
answers = [2,"air","jethalal",username]
options = [2, 5, 7, 0, 'air', 'grass', 'water', 'lava', 'babitaji', 'champaklal', 'popatlal', 'jethalal', 'sohan', 'rohan', 'mohan', 'rohit']

a = 0
b = 4
ruppes = 0

for i in question:
    print(i)
    print(options[a:b])
    ans = input("write your answer:" )
    a = a+4
    b = b+4
    if ans.isdigit():
        ans = int(ans)
    if ans in answers:
        print("correct answers")
        ruppes = ruppes+10000
    else:
        print("wrong answer")

print("YOU WON TOTAL", ruppes , "AS PRIZE, THANK YOU , FOR PLAYING.")
        

