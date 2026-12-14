word = ("neeraj")
user = input("Enter alphabet : ")
# for i in (word):
    # print(i)

def word_guessing(user):
    for i in word:
        if i == user:
            return i
            
            break
    else:
        print("not match")



def structure():
    print(10 * "//", "\n") 
    print("WELCOME TO WORD GUESSING \n")
    print(10 * "//", "\n") 

    user = input("Enter any alphabet : ")


word_guessing(user)
