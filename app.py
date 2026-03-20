import threading
from pynput import keyboard, mouse
import time
import os
import sys
import subprocess

log_file = "log.txt"
mouse_log_file = "mouse_log.txt"
apm_file = "apm.txt"
current_dir = os.path.dirname(os.path.abspath(__file__))
log_file = os.path.join(current_dir, log_file)
mouse_log_file = os.path.join(current_dir, mouse_log_file)
save_interval = 60
start_time = time.time()
last_saved_time = start_time
total_actions = 0

counts = {}
mouse_clicks = {
    'left_click': 0,
    'right_click': 0,
    'middle_click': 0
}

def wipe_logs():
    with open(log_file, "w") as f:
        f.truncate(0)
    with open(mouse_log_file, "w") as f:
        f.truncate(0)
    with open(apm_file, "w") as f:
        f.truncate(0)

def save_all():
    save_counts()
    save_mouse_stats()
    apm_calc()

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
        apm_calc()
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

def apm_calc():
    global last_saved_time, start_time, total_actions
    with open(log_file, "r") as f:
        lines = f.readlines()
        total_keys = sum(int(line.split(" - ")[1]) for line in lines)
    with open(mouse_log_file, "r") as f:
        lines = f.readlines()
        total_clicks = sum(int(line.split(" - ")[1]) for line in lines)

    total_actions = total_clicks + total_keys
    elapsed_time = time.time() - start_time
    
    if elapsed_time >= 60:
        apm = total_actions / (elapsed_time / 60)
    else:
        apm = 0

    with open(apm_file, "w") as f:
        f.write(f"Session APM: {apm}\n")
        f.write(f"Total Keys: {total_keys}\n")
        f.write(f"Total Clicks: {total_clicks}\n")
        f.write(f"Combined Presses: {total_actions}\n")
        f.write(f"Elapsed Time: {elapsed_time / 60:.2f} minutes\n")

def listen_for_terminal_input(keyboard_listener, mouse_listener):
    while True:
        time.sleep(1)
        user_input = input("Enter 'exit' to stop the program: ")
        if user_input.lower() == "exit":
            end_program(keyboard_listener, mouse_listener)
            break
        else:
            print("Invalid input. Please enter 'exit' to stop the program.")

def start_listeners():
    print("                           ----------------------------------------------------------------                             ")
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
        ██   ███  ██              
            ████                  Starting keylogger...
           ██  ██                 Starting keyboard listener...
            ████                  Starting mouse listener...
       ████ ████ ████             Starting APM calculator...
      ██   █    █   ██            
     ██              ██     
     ██              ██     
      ██    ████    ██      
       ██████  ██████       
    """)
    print("========================================================================================================================")
    print("                           ----------------------------------------------------------------                             ")
    wipe_logs()
    keyboard_listener = keyboard.Listener(on_press=on_press)
    mouse_listener = mouse.Listener(on_click=on_click)

    keyboard_listener.start()
    mouse_listener.start()
    
    time.sleep(2)
    terminal_input_thread = threading.Thread(target=listen_for_terminal_input, args=(keyboard_listener, mouse_listener))
    terminal_input_thread.daemon = True 
    terminal_input_thread.start()
    print("========================================================================================================================")
    print(f"""
                                
             ██             
            ████                        
            ████                  Keylogger by xZexiion     
           ██  ██                 https://github.com/xZexiion
            ████                        
      ████  ████  ████      
█████    ████  ████    █████      
    █████████████████████         
        ██   ███  ██              Logs wiped successfully.
            ████                  
           ██  ██                 
            ████                  APM calculator active.
       ████ ████ ████             Listeners started successfully.
      ██   █    █   ██            Keylogger is running. Logs will be saved every {save_interval} seconds or upon exiting the program.
     ██              ██     
     ██              ██     
      ██    ████    ██      
       ██████  ██████       
    """)
    print("========================================================================================================================")
    print("                           ------------------------------------------------------------------                           ")

    keyboard_listener.join()
    mouse_listener.join()

def end_program(keyboard_listener, mouse_listener):
    print("                           ------------------------------------------------------------------                           ")
    time.sleep(1)
    print("========================================================================================================================")
    print(f"""
                                
             ██             
            ████                        
            ████                  Keylogger by xZexiion     
           ██  ██                 https://github.com/xZexiion
            ████                        
      ████  ████  ████      
█████    ████  ████    █████      
    █████████████████████         
        ██   ███  ██              Saving data....
            ████                  
           ██  ██                 
            ████                 
       ████ ████ ████            
      ██   █    █   ██            
     ██              ██     
     ██              ██     
      ██    ████    ██      
       ██████  ██████       
    """)
    print("========================================================================================================================")
    print("                           ------------------------------------------------------------------                           ")
    print("========================================================================================================================")
    save_all()
    time.sleep(1)
    print(f"""
                                
             ██             
            ████                        
            ████                  Keylogger by xZexiion     
           ██  ██                 https://github.com/xZexiion
            ████                        
      ████  ████  ████      
█████    ████  ████    █████      
    █████████████████████         
        ██   ███  ██              Data saved successfully.
            ████                  Stopping listeners and attempting to open log files...
           ██  ██                 
            ████                 
       ████ ████ ████            
      ██   █    █   ██            
     ██              ██     
     ██              ██     
      ██    ████    ██      
       ██████  ██████       
    """)
    print("========================================================================================================================")
    print("                           ------------------------------------------------------------------                           ")
    print("========================================================================================================================")
    time.sleep(1)
    if sys.platform == 'win32':
        subprocess.run(['start', log_file], shell=True)
        subprocess.run(['start', mouse_log_file], shell=True)
        subprocess.run(['start', apm_file], shell=True)
        print(f"""
                                
             ██             
            ████                        
            ████                  Keylogger by xZexiion     
           ██  ██                 https://github.com/xZexiion
            ████                        
      ████  ████  ████      
█████    ████  ████    █████      
    █████████████████████         
        ██   ███  ██              Log files opened successfully.
            ████                  Exiting program...
           ██  ██                 
            ████                 
       ████ ████ ████            
      ██   █    █   ██            
     ██              ██     
     ██              ██     
      ██    ████    ██      
       ██████  ██████       
    """)
        print("========================================================================================================================")
        print("                           ------------------------------------------------------------------                           ")
        time.sleep(1)
        print("========================================================================================================================")
        print(f"""
                                
             ██             
            ████                        
            ████                  Keylogger by xZexiion     
           ██  ██                 https://github.com/xZexiion
            ████                        
      ████  ████  ████      
█████    ████  ████    █████      
    █████████████████████         
        ██   ███  ██              
            ████                  Exit Successful.
           ██  ██                 
            ████                 
       ████ ████ ████            
      ██   █    █   ██            
     ██              ██     
     ██              ██     
      ██    ████    ██      
       ██████  ██████       
    """)
        print("========================================================================================================================")
        print("                           ------------------------------------------------------------------                           ")

    elif sys.platform == 'darwin':
        subprocess.run(['open', log_file])
        subprocess.run(['open', mouse_log_file])
        subprocess.run(['open', apm_file])
        print("Log files opened successfully.")
        print("Exiting program...")
        print("Exit successful.")


    else:
        subprocess.run(['xdg-open', log_file])
        subprocess.run(['xdg-open', mouse_log_file])
        subprocess.run(['xdg-open', apm_file])
        print("Log files opened successfully.")
        print("Exiting program...")
        print("Exit successful.")


    keyboard_listener.stop()
    mouse_listener.stop()

if __name__ == "__main__":
    start_listeners()