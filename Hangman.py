import random
words =["happy","sad","ugly","careful"]
hangman =[
  """
+--+
    |
    |
    |
    |
=======
   """,
   """
+--+
 |  |
    |
    |
    |
    |
===== 
   """,
   """ 
+--+
 |  |
 O  |
    |
    |
    |
=====  
   """,
   """ 
+--+
 |  |
 O  |
/|  |
    |
    |
=====   
   """,
   """
 +--+
   |  |
   O  |
  /|\ |
      |
      |
===== 
    """,
    """
  +--+
   |  |
   O  |
  /|\ |
  /   |
      |
===== 
    """,
    """ 
   +--+
   |  |
   O  |
  /|\ |
  / \ |
      |
===== """] # قائمه لتخزين الاشكال علشان هحتاجها 

random_word =random.choice(words)
space =["_"] * len(random_word)
print(" ".join(space))
print(hangman[0])

tries =6 # هنا انا عملت متغير ل تخزين عدد المحاولات المتاحه لدي المستخدم

wrong_letters =[] # قائمه لتخزين الحروف التي تم تخمينها من قبل 

while "_" in space and tries >0: 
    guessed =input("Please gusses a letter: ").lower() # خمن الحرف
    if guessed not in random_word:
        if guessed in wrong_letters: # هل الحرف تم تخمينه قبل ذلك 
            print(f"You already guessed {guessed} and it's wrong. No try lost!")
        else: 
            wrong_letters.append(guessed)
            tries-=1                  
            print(hangman[6-tries]) 

    for posstion in range(len(random_word)): 
        if random_word[posstion] ==guessed:
            space[posstion]=guessed

    print(" ".join(space))
    print(f"You have {tries} more tries..")

if tries ==0:
    print(f""" 
        *********
        YOU LOSE 
        *********
        {hangman[-1]}
        """)
else:
    print(""" 
        ********
        YOU WIN
        ******** 
        """)
