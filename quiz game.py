import threading
import time
import sys

# Shared flag for timing
time_out = False

# Countdown timer function
def countdown(seconds):
    global time_out
    for i in range(seconds, 0, -1):
        sys.stdout.write(f"\r⏱️ Time Left: {i:2d} seconds ")
        sys.stdout.flush()
        time.sleep(1)
        if time_out:
            return
    print("\n⏰ Time's up!")
    time_out = True


questions = [
    ["Who invented Python?", "Van Rossum", "Dennis", "Bjarne", "James", 1],
    ["Python invented in which year?", 1998, 1990, 1989, 1991, 3],
    ["Which of the following is int?", "balu", 65, 65.4, "true", 2],
    ["Which of the following is the correct extension of a Python file?", ".python", ".pl", ".py", ".p", 3],
    ["Which character is used for single-line comments in Python?", "!", "@", "#", "%", 3]
]

levels = [1000, 2000, 4000, 8000, 10000]
money = 0

for i in range(len(questions)):
    question = questions[i]
    print(f"\n💰 Question for ₹{levels[i]}")
    print("Question:", question[0])
    print(f"a. {question[1]}   b. {question[2]}   c. {question[3]}   d. {question[4]}")

    time_out = False
    # Start countdown in a separate thread
    timer_thread = threading.Thread(target=countdown, args=(30,))
    timer_thread.start()

    try:
        reply = input("\n👉 Enter your answer (1-4): ")
        time_out = True  # Stop countdown when user answers
        timer_thread.join()
    except KeyboardInterrupt:
        print("\nGame interrupted!")
        break

    if not reply.isdigit():
        print("\n❌ Invalid input! Exiting game.")
        break

    reply = int(reply)

    if time_out and reply == question[-1]:
        print(f"✅ Correct! You have won ₹{levels[i]}")
        if i == 2:
            money = 2000
        elif i == 3:
            money = 4000
        elif i == 4:
            money = 10000
    elif time_out and reply != question[-1]:
        print("❌ Wrong answer!")
        break
    else:
        print("⏰ Time’s up! You didn’t answer in time.")
        break

print(f"\n🏁 You are taking ₹{money} home.")


# Function to handle timeout
def time_up():
    print("\n⏰ Time's up! You took too long.")
    global time_out
    time_out = True

Questions=[
    ["Who is known as the Father of the Nation of India?","Jawaharlal Nehru","Mahatama Gandhi","Subhas Chandra Boss","Sardar Patel",2],
    ["Which is the largest planet in  our solor system?","Earth","saturn","jupiter","nepturn",3],
    ["Who wrote the Indian Nation Antham","Bankim Chandra Chatterjee","Rabindranath Tagore","Sarojini Naidu","Subhas Chandra Bose",2],
    ["Which is the national animal of India?","Lion","Elephant","Tiger","Peacock",3],
    ["What is the capital of Australia?","Sydney","Melbourne","Canberra","Perth",3],
    ["Who discovered gravity?","Isaac Newton","Albert Einstein","Galileo Galilei","Charles Darwin",1],
    ["Which is the smallest continent in the world?","Europe","Australia","Antarctica","South America",2],
    ["What is the chemical symbol for water?","O2","H2","H2O","CO2",3],
    ["Who was the first President of India?","Dr. Rajendra Prasad","Dr. B. R. Ambedkar","Jawaharlal Nehru","S. Radhakrishnan",1],
    ["What is the currency of India?","Dollar","Yen","Inr","Won",3],
    ]
Levels=[100,200,500,1000,1500,2000,2500,3000,5000,10000]  
Money=0  
for i in range (0,len(Questions)):
        Question=Questions[i]
        print(f"\n Questions for rs.{Levels[i]}")
        print("Question:",Question[0])
        print(f"a.{Question[1]}   b.{Question[2]}")
        print(f"c.{Question[3]}   d.{Question[4]}")
        time_out = False
        timer = threading.Timer(30.0, time_up)
        timer.start()
        try:
            reply=int(input("Enter your answer(1-4)"))
        except ValueError:
            print("Invalid input! Exiting the game.")
            timer.cancel()
            break
        timer.cancel()

        if time_out:
            print("❌ You failed to answer in time!")
            break
            if(reply==Question[-1]):
                print(f"Crrect answer, you have won Rs.{Levels[i]}")
                if(i==3):
                    Money=500
                elif(i==6):
                    Money=2000
                elif(i==9):
                    Money=10000
            else:
                print("Wrong answer!")
                break
print(f"Your money to take home is {Money}")

            
