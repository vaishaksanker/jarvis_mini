from gemini_ai import ask_gemini
from speech import speak
from logger import log_conversation
from commands import execute_command


print("=" * 40)
print("JARVIS AI ASSISTANT STARTED")
print("Type 'exit' to quit")
print("=" * 40)

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        speak("Goodbye. Have a nice day.")
        break

    command_response = execute_command(user_input)

    if command_response:
        response = command_response
    else:
        response = ask_gemini(user_input)

    log_conversation(user_input, response)

    
    speak(response)