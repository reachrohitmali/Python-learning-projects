print("Welcome user in our encrypted world")
option = ("1. Encrypt your message,\n2. Decrypt your message,\n3. Quit")
print(option)
user_input = input("Enter your option: ")
encrypting_words = ["", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "+", "=", "{", "}", "[", "]", "|", "\\", ";", ":", "'", "\"", "<", ">", ",", ".", "/", "?"]


def  encrypt(input_message):
    if input_message == "":
        print("Please enter your message")
    else :
        if len(input_message) <= 3:
            reverse_message = input_message[::-1]
            print("Your encrypted message is: ", reverse_message)
        else:
            input_message = list(input_message)
            input_message.append(input_message.pop(0))
            for i in range(0, 3):
                ranwords=encrypting_words.pop()
                input_message.append(ranwords)
                input_message = input_message[::-1]

                ranwords=encrypting_words.pop()
                input_message.append(ranwords)
                input_message = input_message[::-1]

            input_message = "".join(input_message)
            print("Your encrypted message is: ", input_message)

def decrypt(input_message):
    if input_message == "":
        print("Please enter your message")
    else:
        if len(input_message) <= 3:
            input_message = input_message[::-1]
            print("Your decrypted message is: ", input_message)
        else:
            input_message = list(input_message)
            for i in range(0,3):
                input_message = input_message[::-1]
                input_message.pop(0)
                input_message.pop(len(input_message)-1)
            input_message.append(input_message.pop(0))
            input_message = "".join(input_message)
            input_message = input_message[::-1]
            print("Your decrypted message is: ", input_message)


if user_input in option:
    if user_input =="1":
        message = input("Enter your messgae: ")
        encrypt(message)
    elif user_input =="2":
        message = input("Enter your messgae: ")
        decrypt(message)
