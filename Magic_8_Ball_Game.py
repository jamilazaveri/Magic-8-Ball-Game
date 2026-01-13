import random
import time
print('\nWelcome to the Magic 8 Ball Game!')
time.sleep(1)
question = input('\nQuestion: ')
print("\n🔮 Shaking the Magic 8 Ball...\n")
time.sleep(2)
random_number = random.randint(1, 9)
if random_number==1:
  print("\nMagic 8 Ball: Yes - definitely.")
elif random_number==2:
  print("\nMagic 8 Ball: It is decidedly so.")
elif random_number==3:
  print("\nMagic 8 Ball: Without a doubt.")
elif random_number==4:
  print("\nMagic 8 Ball: Reply hazy, try again.")
elif random_number==5:
  print("\nMagic 8 Ball: Ask again later.")
elif random_number==6:
  print("\nMagic 8 Ball: Better not tell you now.")
elif random_number==7:
  print("\nMagic 8 Ball: My sources say no.")
elif random_number==8:
  print("\nMagic 8 Ball: Outlook not so good.")
elif random_number==9:
  print("\nMagic 8 Ball: Very doubtful.")
else:
    rare_response = input("The spirits are confused today…")
    print("\nMagic 8 Ball:", rare_response)




