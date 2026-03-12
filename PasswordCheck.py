
#Point system
point = 0

Pass = input("Enter Password: ")

#Character checks
Char = len(Pass)
Num = any(x.isdigit() for x in Pass)
Upper = any(x.isupper() for x in Pass)
Lower = any(x.islower() for x in Pass)
Spec = any(not x.isalnum() for x in Pass)

#Checks for character count
if Char < 8:
    print("Password is too short")
else:
    point += 1

#Checks for upper and lower case letters
if Upper and Lower:
    point += 2
elif Upper != True and Lower == True:
    print("Add a Upper case letter")
    point += 1
elif Upper == True and Lower != True:
    print("Add a Lower case letter")
    point += 1
else:
    print("Add a Upper and lower case letter")

#Checks for special characters
if any(x in Spec for x in Pass):
    point += 1
else:
    print("Add a special character")

#Checks for numbers
if Num:
    point += 1
else:
    print("Add a number")

if point <=2:
    print("Password is weak")
elif point == 3 or point == 4:
    print("Password is medium")
elif point == 5:
    print("Password is strong")

#Final score
print(f"Password Strength: {point}/5")

