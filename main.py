🎯 Aim

To develop a simple Python program that reminds users to take medicines at scheduled times.

📖 Description

This project helps users remember to take medicines on time. The system allows users to set reminder times, and when the time matches, it alerts the user with a message.

⚙️ Requirements
Python installed
Modules: time, datetime, winsound (optional for sound)
🧠 Algorithm
Start the program
Ask user to enter medicine name
Ask for reminder time (HH:MM format)
Continuously check current time
If current time matches reminder time
Display alert message
Play sound (optional)
Stop or repeat
 Python Code
import time
from datetime import datetime

def medicine_reminder():
    medicine_name = input("Enter medicine name: ")
    reminder_time = input("Enter reminder time (HH:MM in 24-hour format): ")

    print(f"Reminder set for {medicine_name} at {reminder_time}")

    while True:
        current_time = datetime.now().strftime("%H:%M")

        if current_time == reminder_time:
            print(f"\n Time to take your medicine: {medicine_name}!")
            
            # Optional sound (works in Windows)
            try:
                import winsound
                winsound.Beep(1000, 1000)
            except:
                print("Sound not supported on this system.")
            
            break
        
        time.sleep(30)  # check every 30 seconds

medicine_reminder()
 Features
Easy to use
Real-time clock checking
Custom medicine names
Sound alert (optional)
 Future Enhancements
Add multiple reminders
GUI using Tkinter
Store data in file/database
Mobile notification integration
 Conclusion
The Medicine Reminder System is a simple and useful application that helps users maintain their health by ensuring timely medication using Python programming.
