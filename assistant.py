import os
import webbrowser
import datetime
import random
now = datetime.datetime.now()
def introduce():
    print("Mark: Hello! I am Mark, your personal assistant. \nHow can I assist you today?")

def greet():
    print("Mark: Hello sir, How can I help you today?")

def creator():
    print("Mark: I was created by Lord Pavan using Python.")

def current_time():
    print("Current time is: ", now.time())

def current_date():
    print("Mark : Current date is: ", now.date())

def current_date_and_time():
    print("Mark : Current date and time is: ", now)

def motivate():
    quotes = [
        "Success is not final, failure is not fatal: It is the courage to continue that counts. - Winston Churchill",
        "Pain is inevitable. Suffering is optional. - Haruki Murakami",
        "Discipline beats motivation. - Jocko Willink",
        "Every expert was once a beginner. - Helen Hayes",
        "Don't ever give up. Great things take time. - Mark",
        "Does your girl thinks you are a loser? Good. I want u to deal with your problems by becoming rich - Boss"

    ]

    print("Mark: Here's a motivational quote for you:")
    print(random.choice(quotes))

def open_notepad():
    print("Mark: Opening Notepad...")
    os.system("notepad")

def open_calculator():
    print("Mark: Opening Calculator...")
    os.system("calc")

def open_vscode():
    print("Mark: Opening Visual Studio Code...")
    os.system("code")
def open_browser():
    print("Mark: Opening your default web browser...")
    webbrowser.open("https://www.google.com")

def open_youtube():
    print("Mark: Opening YouTube...")
    webbrowser.open("https://www.youtube.com")

def open_chatgpt():
    print("Mark: Opening ChatGPT...")
    webbrowser.open("https://chat.openai.com")

def weather():
    print("Mark: Weather feature is coming soon!")

def news():
    print("Mark: News feature is coming soon!")

def farewell():
    print("Mark: Goodbye! Have a great day!")

