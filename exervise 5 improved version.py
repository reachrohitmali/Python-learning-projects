import random

print("Welcome to the message encryptor and decryptor")
sym = "hseiur9w83r23o8rohfsoe09q389264873W%$^*(&)(YTDCGVUKJHU&^$WSEXCVBUIOLKJ"

def encryption(input_message):
    if len(input_message)<=3: return print("Your encrypted message is: ", input_message[::-1])
    rev = input_message + input_message[0]
    rev[::-1]
    result  = [random.choice(sym) , random.choice(sym) , random.choice(sym)]
    for i in rev:
        result.append(i)
        result.append(random.choice(sym))

    result = "".join(result)
    return result
  

def decryption(input_message):
    if len(input_message)<=3: return print("your decrypted message is: ", input_message[::-1])
    result = input_message[3::2]
    result = result[::-1]
    result = list(input_message[3::2])
    result.pop(len(result)-1)
    result = "".join(result)
    return result

userinput = input("\n1. Encrypt your message\n2. Decrypt your message\n3. Quit\nEnter your option: ")
if userinput == "1" or userinput == "2":
    message = input("Enter your message: ")
    print(encryption(message) if userinput == "1" else decryption(message))
