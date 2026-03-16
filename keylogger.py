import threading
from pynput import keyboard, mouse
import time
import os
import sys
import subprocess

log_file = "log.txt"
mouse_log_file = "mouse_log.txt"
current_dir = os.path.dirname(os.path.abspath(__file__))
log_file = os.path.join(current_dir, log_file)
mouse_log_file = os.path.join(current_dir, mouse_log_file)
save_interval = 10


counts = {}
mouse_clicks = {
    'left_click': 0,
    'right_click': 0,
    'middle_click': 0
}

last_saved_time = time.time()

def wipe_logs():
    with open(log_file, "w") as f:
        f.truncate(0)
    with open(mouse_log_file, "w") as f:
        f.truncate(0)

def save_all():
    save_counts()
    save_mouse_stats()


def save_counts():
    with open(log_file, "w") as f:
        for key, count in counts.items():
            f.write(f"{key} - {count}\n")

def save_mouse_stats():
    with open(mouse_log_file, "w") as f:
        for button, count in mouse_clicks.items():
            f.write(f"{button} - {count}\n")

def normalize_key(key):
    try:
        return key.char
    except AttributeError:
        return str(key).replace("Key.", "")

def save_data_periodically():
    global last_saved_time
    if time.time() - last_saved_time >= save_interval:
        save_counts()
        save_mouse_stats()
        last_saved_time = time.time()

def on_press(key):
    k = normalize_key(key)
    if k in counts:
        counts[k] += 1
    else:
        counts[k] = 1

    save_data_periodically()

def on_click(x, y, button, pressed):
    if pressed:
        if button == mouse.Button.left:
            mouse_clicks['left_click'] += 1
        elif button == mouse.Button.right:
            mouse_clicks['right_click'] += 1
        elif button == mouse.Button.middle:
            mouse_clicks['middle_click'] += 1

    save_data_periodically()

def listen_for_terminal_input(keyboard_listener, mouse_listener):
    while True:
        user_input = input("Enter 'exit' to stop the program: ")
        if user_input.lower() == "exit":
            end_program(keyboard_listener, mouse_listener)
            break
        else:
            print("Invalid input. Please enter 'exit' to stop the program.")


def start_listeners():
    print("========================================================================================================================")
    print(f"""
                                
             ██             
            ████                        
            ████                  Keylogger by xZexiion     
           ██  ██                 https://github.com/xZexiion
            ████                        
      ████  ████  ████      
█████    ████  ████    █████      Starting terminal thread for 'exit' command... 
    █████████████████████         Wiping logs....
        ██   ███  ██              Logs wiped successfully.
            ████                  Starting keylogger...
           ██  ██                 Starting keyboard listener...
            ████                  Starting mouse listener...
       ████ ████ ████             Listeners started successfully.
      ██   █    █   ██            Keylogger is running. Logs will be saved every {save_interval} seconds or upon exiting the program.
     ██              ██     
     ██              ██     
      ██    ████    ██      
       ██████  ██████       
    """)
    wipe_logs()
    keyboard_listener = keyboard.Listener(on_press=on_press)
    mouse_listener = mouse.Listener(on_click=on_click)
    print("========================================================================================================================")

    keyboard_listener.start()
    mouse_listener.start()

    terminal_input_thread = threading.Thread(target=listen_for_terminal_input, args=(keyboard_listener, mouse_listener))
    terminal_input_thread.daemon = True 
    terminal_input_thread.start()

    keyboard_listener.join()
    mouse_listener.join()


def end_program(keyboard_listener, mouse_listener):
    print("========================================================================================================================")
    print("Saving data...")
    save_all()
    print("Data saved successfully.")
    print("Stopping listeners and attempting to open log files...")
    print("========================================================================================================================")
    if sys.platform == 'win32':
        subprocess.run(['start', log_file], shell=True)
        subprocess.run(['start', mouse_log_file], shell=True)
        print("Log files opened successfully.")
        print("Exiting program...")
        print("Exit successful.")

    elif sys.platform == 'darwin':
        subprocess.run(['open', log_file])
        subprocess.run(['open', mouse_log_file])
        print("Log files opened successfully.")
        print("Exiting program...")
        print("Exit successful.")


    else:
        subprocess.run(['xdg-open', log_file])
        subprocess.run(['xdg-open', mouse_log_file])
        print("Log files opened successfully.")
        print("Exiting program...")
        print("Exit successful.")


    keyboard_listener.stop()
    mouse_listener.stop()
    

if __name__ == "__main__":
    start_listeners()