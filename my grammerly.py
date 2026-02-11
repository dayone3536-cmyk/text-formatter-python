print("------welcome to my app---------------")
ask = input("paste your paragraph here NOTE: do not give any numbers")
text = ask 
capital = input("Do you want it to be capitalized??(y/n))").lower()
if capital == 'y':
    text = text.capitalize()

spaces = input("do you want spaces in the front and at the back removed??(y/n)").lower()
if spaces == 'y':
    text = text.strip()

capitil = input("do you want every first letter every word to be capitalized (y/n)").lower()
if capitil== 'y':
    text = text.title()

count = input("do you want to know the word  and charecter count ??(y/n)").lower()

if count == 'y':
    word_count = len(text.split())
    charecter_count = len(text)

print("the word count is" , word_count)
print("the charecter count is" , charecter_count)

print("before", ask)
print("after ",text)