import assistant

def execute(command):
    command = command.lower().strip()

    if command == "hello mark" or command == "hi mark" or command == "hello" or command == "hi":
            assistant.greet()
    
    elif command == "introduce yourself" or command == "who are you" or command == "introduce":
            assistant.introduce()
    
    elif command == "who created you" or command == "creator":
            assistant.creator()
    
    elif command == "motivate me" or command == "motivate":
            assistant.motivate()
    
    elif command == "time" or command == "current time":
            assistant.current_time()
    
    elif command == "date" or command == "current date":
            assistant.current_date()
    
    elif command == "date and time" or command == "current date and time":
            assistant.current_date_and_time()
    
    elif command == "open notepad":
            assistant.pen_notepad()
    
    elif command == "open calculator" or command == "open calc":
            assistant.open_calculator()
    
    elif command == "open browser" or command == "open chrome" or command == "open google":
            assistant.open_browser()
    
    elif command == "open youtube":
            assistant.open_youtube()
    
    elif command == "open chatgpt":
            assistant.open_chatgpt()
    
    elif command == "open vscode":
            assistant.open_vscode()

    elif command == "weather":
           assistant.weather()
    
    elif command == "news":
           assistant.news()

    elif command == "bye" or command == "goodbye":
            assistant.farewell()
            return False
    
    else:
        print("Mark: I'm sorry, I didn't understand that command. Please try again.")