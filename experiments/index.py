'''
msg=input(">")
words=msg.split(' ')
emojis={
    ":)":"😀",":(":"🙁",
}
for word in words:
msg=emojis.get(word,word) + " "
    print(msg)
    '''


 
'''def greet_user(name):
    print(f"Hi {name}")
    print("Welcome aboard")
    

print("Start")
greet_user("Aarav")
greet_user("Nikhil")
print("Finish")'''



''''class mammals:
    def walk(self):
        print("I can walk")
class Dog(mammals):
    pass
class cat(mammals):
    def meow(self):
        print("I can meow")'''
'''
import random
members=["Aarav","Nikhil","Rohit","Ramesh"]
leader=random.choice(members)
print(leader)'''

import random
class Dice:
    def roll(self):
        first=random.randint(1,6)
        second=random.randint(1,6)
        return first, second
dice=Dice()
print(dice.roll())