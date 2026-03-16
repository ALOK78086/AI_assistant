import os
import webbrowser
import pyautogui
import subprocess
from config import COMMON_FOLDERS

def execute(action, target=None):

    print("DEBUG action =", action, "target =", target)

    if action == "open_google":
        webbrowser.open("https://google.com")

    elif action == "open_youtube":
        webbrowser.open("https://youtube.com")

    elif action == "open_folder":
        if target:
            target = target.lower().strip()

        if target in COMMON_FOLDERS:
            folder_path = COMMON_FOLDERS[target]
            print("DEBUG opening folder:", folder_path)

            if os.path.exists(folder_path):
                os.startfile(folder_path)
            else:
                print("Folder path nahi mila:", folder_path)
        else:
            print("Target folder memory me nahi mila:", target)

    elif action == "open_notepad":
        subprocess.Popen(["notepad.exe"])

    elif action == "open_calculator":
        subprocess.Popen(["calc.exe"])

    elif action == "open_vscode":
        code_path = r"C:\Users\alokk\AppData\Local\Programs\Microsoft VS Code\Code.exe"
        if os.path.exists(code_path):
            subprocess.Popen([code_path])
        else:
            print("VS Code path nahi mila")

    elif action == "screenshot":
        img = pyautogui.screenshot()
        img.save("screenshot.png")

    elif action == "volume_up":
        pyautogui.press("volumeup")

    elif action == "volume_down":
        pyautogui.press("volumedown")