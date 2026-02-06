

 
# # Mini Project – 1 Student Grades Analyzer

# students = {
#     "John": 85,
#     "Emma": 92,
#     "Liam": 78,
#     "Olivia": -1,  # Absent
#     "Sophia": 90,
#     "James": 65
# }

# total_marks = 0
# count = 0

# print("Student Rankings:")

# for index, (name, marks) in enumerate(students.items(), start=1):
#     if marks == -1:
#         continue  # Skip absent students

#     total_marks += marks
#     count += 1
#     print(f"{index}. {name} - {marks} marks")

# # Calculate average marks
# avg_marks = total_marks / count if count > 0 else 0
# print(f"\nClass Average Marks: {avg_marks}")

# # Identify top performers
# print("\nTop Performers:")
# for name, marks in students.items():
#     if marks >= 80:
#         print(f"🏆 {name} - {marks} marks")


# #Mini Project – 2 Number Pyramid Generator
# rows = int(input("Enter number of rows for the pyramid: "))

# if rows < 0:
#     print("Invalid input. Exiting...")
# else:
#     for i in range(1, rows + 1):
#         if i % 2 == 0:
#             continue  # Skip even rows

#         for j in range(i):
#             print(i, end=" ")
#         print()

# #Mini Project - 3 ATM PIN Verification System
# correct_pin = "1234"  # Set the correct PIN
# attempts = 3

# while attempts > 0:
#     pin = input("Enter your 4-digit PIN: ")

#     if pin == correct_pin:
#         print("✅ Access Granted!")
#         break  # Exit the loop if PIN is correct
#     else:
#         attempts -= 1
#         print(f"❌ Incorrect PIN! {attempts} attempts left.")

#         if attempts == 0:
#             print("🚫 Access Denied. Your account is locked.")
#         else:
#             continue  # Go to the next attempt

# #Mini Project 4: Number Guessing Game
# import random

# secret_number = random.randint(1, 20)
# attempts = 5

# while attempts > 0:
#     guess = int(input("Guess a number between 1 and 20: "))

#     if guess == secret_number:
#         print("🎉 Congratulations! You guessed the correct number!")
#         break  # Exit the loop when guessed correctly

#     elif guess > secret_number:
#         print("📉 Too high! Try again.")

#     else:
#         print("📈 Too low! Try again.")

#     attempts -= 1

#     if attempts == 0:
#         print(f"❌ Out of attempts! The correct number was {secret_number}.")
#     else:
#         pass  # Placeholder for future enhancements



# #Mini Project – 5  Word Frequency Counter

# sentence = input("Enter a sentence: ")

# # Convert sentence to lowercase and split into words
# words = sentence.lower().split()

# # Dictionary to store word frequency
# word_count = {}

# for word in words:
#     word_count[word] = word_count.get(word, 0) + 1

# # Display result
# print("\nWord Frequency:")
# for word, count in word_count.items():
#     print(f"{word} : {count}")



#Mini Project 6: Triangle Pattern Generator
# Mini Project 2: Triangle Pattern Generator

# rows = int(input("Enter the number of rows: "))

# print("\nTriangle Pattern:")

# for i in range(1, rows + 1):
#     for j in range(2 * i - 1):
#         print("*", end=" ")
#     print()

# print("\nTriangle generation completed.")


#Mini Project 7: To-Do List Manager (Using while, continue, break, else)
# tasks = []

# while True:
#     print("\n--- To-Do List Manager ---")
#     print("1. Add Task")
#     print("2. View Tasks")
#     print("3. Remove Task")
#     print("Type 'exit' to quit")

#     choice = input("Enter your choice: ")

#     if choice == "exit":
#         print("Exiting To-Do List Manager. Goodbye!")
#         break

#     if choice == "1":
#         task = input("Enter task to add: ")
#         tasks.append(task)
#         print("Task added successfully!")

#     elif choice == "2":
#         if not tasks:
#             print("No tasks available.")
#             continue

#         print("\nYour Tasks:")
#         for i in range(len(tasks)):
#             print(f"{i + 1}. {tasks[i]}")

#     elif choice == "3":
#         if not tasks:
#             print("No tasks to remove.")
#             continue

#         for i in range(len(tasks)):
#             print(f"{i + 1}. {tasks[i]}")

#         num = int(input("Enter task number to remove: "))

#         if num < 1 or num > len(tasks):
#             print("Invalid task number.")
#             continue

#         removed = tasks.pop(num - 1)
#         print(f"Task '{removed}' removed successfully!")

#     else:
#         print("Invalid choice. Please try again.")

# else:
#     print("Program ended normally.")


#Mini Project 8: Simple Banking System (Using while, continue, break, pass, else)# Mini Project 4: Simple Banking System

balance = 10000

while True:
    print("\n--- Simple Banking System ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("Type 'quit' to exit")

    choice = input("Enter your choice: ")

    if choice == "quit":
        print("Thank you for using the banking system.")
        break

    elif choice == "1":  # Deposit
        amount = int(input("Enter amount to deposit: ₹"))
        if amount <= 0:
            print("Invalid deposit amount.")
            continue
        balance += amount
        print(f"₹{amount} deposited successfully.")

    elif choice == "2":  # Withdraw
        amount = int(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("Invalid withdrawal amount.")
            continue
        if amount > balance:
            print("Insufficient balance.")
            continue
        balance -= amount
        print(f"₹{amount} withdrawn successfully.")

    elif choice == "3":  # Check Balance
        print(f"Current Balance: ₹{balance}")

    else:
        print("Invalid choice.")
        pass  # Placeholder for future menu options

else:
    print("Banking system closed.")
