import os
import shutil
import time
import threading
import urllib.request
from datetime import datetime

# ---------------- CONFIG ----------------
BASE_FOLDER = "test_folder"

# ---------------- FILE ORGANIZER ----------------
def file_organizer(folder):
    print("File Organizer started (real-time)")

    seen_files = set()

    while True:
        try:
            for file in os.listdir(folder):
                file_path = os.path.join(folder, file)

                if os.path.isfile(file_path) and file not in seen_files:
                    seen_files.add(file)

                    ext = file.lower().split('.')[-1]

                    if ext in ["jpg", "jpeg", "png"]:
                        target = os.path.join(folder, "Images")
                    elif ext in ["pdf", "docx", "txt"]:
                        target = os.path.join(folder, "Documents")
                    else:
                        continue

                    os.makedirs(target, exist_ok=True)
                    shutil.move(file_path, os.path.join(target, file))
                    print(f"Moved {file} → {os.path.basename(target)}")

        except Exception as e:
            print("File Organizer error:", e)

        time.sleep(2)


# ---------------- WEBSITE MONITOR ----------------
def website_monitor(url):
    print("Website Monitor started")

    last_status = None

    while True:
        try:
            urllib.request.urlopen(url, timeout=3)
            status = "UP"
        except:
            status = "DOWN"

        if status != last_status:
            print(f"Website is {status}")
            last_status = status

        time.sleep(5)


# ---------------- CLEANUP TASK ----------------
def cleanup(folder):
    print("Cleanup started")

    while True:
        for file in os.listdir(folder):
            if file.endswith(".tmp"):
                os.remove(os.path.join(folder, file))
                print(f"Deleted temp file: {file}")

        time.sleep(10)


# ---------------- REMINDER ----------------
def reminder(reminder_time, message):
    print("Reminder started")

    while True:
        current_time = time.strftime("%H:%M")
        if current_time == reminder_time:
            print(f"REMINDER: {message}")
            break
        time.sleep(30)


# ---------------- MAIN ----------------
if __name__ == "__main__":
    
    os.makedirs(BASE_FOLDER, exist_ok=True)
    

    t1 = threading.Thread(target=file_organizer, args=(BASE_FOLDER,))
    t2 = threading.Thread(target=website_monitor, args=("https://google.com",))
    t3 = threading.Thread(target=cleanup, args=(BASE_FOLDER,))
    t4 = threading.Thread(target=reminder, args=("23:44", "Start Python Practice"))
    
    t1.start()
    t2.start()
    t3.start()
    t4.start()
    
