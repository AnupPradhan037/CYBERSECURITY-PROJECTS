from gtts import gTTS
import os
import platform

try:
    # 1. Read the text file with explicit error handling
    try:
        with open("speech.txt", "r", encoding='utf-8') as f:
            text = f.read().replace("\n", " ")
    except FileNotFoundError:
        print("Error: abc.txt file not found in the current directory.")
        print(f"Current directory: {os.getcwd()}")
        print("Please ensure abc.txt exists in this location or provide the full path.")
        exit()
    except Exception as e:
        print(f"Error reading file: {str(e)}")
        exit()

    # 2. Create the speech file
    try:
        speech = gTTS(text=text, lang='en', slow=False)
        speech.save("voice.mp3")
        print("Successfully created voice.mp3")
    except Exception as e:
        print(f"Error generating speech: {str(e)}")
        print("Please check your internet connection (gTTS requires online access)")
        exit()

    # 3. Play the file
    system = platform.system()
    try:
        if system == "Darwin":  # macOS
            os.system("afplay voice.mp3")
        elif system == "Linux":
            os.system("mpg321 voice.mp3")  # May need: sudo apt install mpg321
        elif system == "Windows":
            os.system("start voice.mp3")
        else:
            print("Audio file created at voice.mp3 - please play it manually")
    except Exception as e:
        print(f"Error playing audio: {str(e)}")

except KeyboardInterrupt:
    print("\nProgram interrupted by user")
except Exception as e:
    print(f"Unexpected error: {str(e)}")