# ================================
# 1. Print each character of "PYTHON"
# ================================
print("1. Characters in PYTHON:")
for ch in "PYTHON":
    print(ch)
print()


# ================================
# 2. Count vowels in a string
# ================================
print("2. Vowel count:")
s = "Programming"
vowels = "aeiouAEIOU"
count = 0
for ch in s:
    if ch in vowels:
        count += 1
print("Vowels:", count)
print()


# ================================
# 3. Reverse a string using for loop
# ================================
print("3. Reverse string:")
text = "PYTHON"
rev = ""
for ch in text:
    rev = ch + rev
print(rev)
print()


# ================================
# 4. Print numbers 1 to 20
# ================================
print("4. Numbers 1 to 20:")
for i in range(1, 21):
    print(i, end=" ")
print("\n")


# ================================
# 5. Even numbers from 2 to 50
# ================================
print("5. Even numbers 2 to 50:")
for i in range(2, 51, 2):
    print(i, end=" ")
print("\n")


# ================================
# 6. Reverse order from 10 to 1
# ================================
print("6. Reverse 10 to 1:")
for i in range(10, 0, -1):
    print(i, end=" ")
print("\n")


# ================================
# 7. Stop when user enters 0
# ================================
print("7. Enter numbers (0 to stop):")
while True:
    num = int(input("Enter number: "))
    if num == 0:
        break
print("Stopped\n")


# ================================
# 8. Skip multiples of 5 (1–50)
# ================================
print("8. Skip multiples of 5:")
for i in range(1, 51):
    if i % 5 == 0:
        continue
    print(i, end=" ")
print("\n")


# ================================
# 9. pass when number is 5
# ================================
print("9. pass example:")
for i in range(1, 11):
    if i == 5:
        pass
    else:
        print(i)
print()


# ================================
# 10. for loop with else
# ================================
print("10. for-else example:")
for i in range(1, 11):
    print(i, end=" ")
else:
    print("\nLoop finished successfully")
print()


# ================================
# 11. enumerate HELLO
# ================================
print("11. HELLO with index:")
for index, char in enumerate("HELLO"):
    print(index, char)
print()


# ================================
# 12. enumerate words in sentence
# ================================
print("12. Words with position:")
sentence = input("Enter a sentence: ")
for index, word in enumerate(sentence.split(), start=1):
    print(index, word)
print()


# ================================
# 13. Multiplication table (1–10)
# ================================
print("13. Multiplication table:")
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i*j:3}", end=" ")
    print()
print()


# ================================
# 14. Infinite loop (WARNING)
# ================================
# Uncomment to run
# while True:
#     print("Hello, World!")


# ================================
# 15. Infinite loop for 5 seconds
# ================================
print("15. Hello World for 5 seconds:")
import time
start = time.time()
while time.time() - start < 5:
    print("Hello, World!")
print()


# ================================
# 16. Infinite loop until 'exit'
# ================================
print("16. Echo until 'exit':")
while True:
    text = input("Enter text: ")
    if text.lower() == "exit":
        break
    print(text)
print()


# ================================
# 17. Even numbers using while
# ================================
print("17. Even numbers (1–20):")
i = 0
while i < 20:
    i += 1
    if i % 2 != 0:
        continue
    print(i, end=" ")
print("\n")


# ================================
# 18. Ignore negative numbers
# ================================
print("18. Enter positive number:")
while True:
    num = int(input("Enter number: "))
    if num < 0:
        continue
    break
print("Positive number entered\n")


# ================================
# 19. Skip multiples of 3
# ================================
print("19. Skip multiples of 3:")
i = 1
while i <= 30:
    if i % 3 != 0:
        print(i, end=" ")
    i += 1
print("\n")


# ================================
# 20. Number guessing game
# ================================
print("20. Guessing game:")
secret = 7
while True:
    guess = int(input("Guess (1–10): "))
    if guess == secret:
        print("Correct!")
        break
print()


# ================================
# 21. Password loop
# ================================
print("21. Password check:")
password = "admin"
while True:
    p = input("Enter password: ")
    if p == password:
        print("Access granted")
        break
print()


# ================================
# 22. ATM PIN system
# ================================
print("22. ATM PIN system:")
pin = "1234"
attempts = 3
while attempts > 0:
    entered = input("Enter PIN: ")
    if entered == pin:
        print("Access Granted")
        break
    attempts -= 1
else:
    print("Account Locked")
print()


# ================================
# 23. Loop with pass
# ================================
print("23. pass loop:")
for i in range(10):
    pass
print("Loop ran 10 times\n")


# ================================
# 24. Placeholder loop
# ================================
print("24. Placeholder loop:")
for i in range(5):
    pass
print("Future implementation\n")


# ================================
# 25. while-else example
# ================================
print("25. while-else:")
i = 1
while i <= 5:
    print(i)
    i += 1
else:
    print("Loop completed successfully")
print()



# ================================
# 26. Break on 'Python'
# ================================
print("26. Enter words:")
while True:
    word = input("Enter word: ")
    if word == "Python":
        print("You entered Python!")
        break
else:
    print("You never entered 'Python'!")
