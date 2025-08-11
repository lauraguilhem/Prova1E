import random
import string

def password_generator(Len_pass=8):
   
    ascii_options = string.ascii_letters 
    number_options = string.digits       
    punt_options = string.punctuation    
    options = ascii_options + number_options + punt_options

   
    password_user = ""

  
    for i in range(Len_pass):
        digit = random.choice(options)
        password_user += digit

    return password_user


choice_user = input("Quantos dígitos na senha? ")


if choice_user.isdigit():
    choice_user = int(choice_user)
   
    generated_password = password_generator(Len_pass=choice_user)
    print(f"Sua senha gerada é: {generated_password}")
else:
    print("Entrada inválida.")

