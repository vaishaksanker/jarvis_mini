from datetime import datetime
import webbrowser
import os

from system_info import get_battery, get_cpu, get_ram

def execute_command(command):

    command = command.lower()

    if "time" in command:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}"

    elif "date" in command:
        return f"Today is {datetime.now().strftime('%d %B %Y')}"

    elif "battery" in command:
        return get_battery()

    elif "cpu" in command:
        return get_cpu()

    elif "ram" in command:
        return get_ram()

    elif "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    elif "google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif "chrome" in command:
        os.system("start chrome")
        return "Opening Chrome"

    elif "vs code" in command:
        os.system("code")
        return "Opening VS Code"

    else:
        return None