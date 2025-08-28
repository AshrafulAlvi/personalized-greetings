#This is a basic practice to make personalized greetings

#Getting inputs from the user
name = input("Hello user. What is your name? ")
age = int(input(f"Hello {name}. How old are you? "))

#Calculating the birthyear of the user
birthyear = 2025 - age

print(f"So, you were born in year {birthyear}. That's amazing!")

#Based on age, ouutputting different info back to the user
if age <= 18:
    print("You have a long prospering life ahead of you")
elif 18 < age < 40:
    print("I wish you a prosper future and career")
else:
    print("You have so much knowledge to share with others!")


