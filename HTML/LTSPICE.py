from robocorp.tasks import task
from robocorp import windows
import time


desktop = windows.desktop()
circuit = r"C:\Users\prade\Documents\LTspice\pmos-switch-circuit.asc"
LTspice = r"C:\Program Files\ADI\LTspice\LTspice.exe"
@task

def runLTspice():
    open_LTspice()
    open_circuit()
    run_simulation()
    time.sleep(2)
    read_voltage_from_log()
    close()
    close_LTspice()


def open_LTspice():
    desktop.windows_run(LTspice)
    l = windows.find_window("name:LTspice", timeout=20)
    l.set_window_pos(0,0,desktop.width,desktop.height)


def open_circuit():
    win = windows.find_window("name:LTspice")
    win.send_keys("{CTRL}o")
    time.sleep(0.5)

    dialog = windows.find_window("regex:.*Open.*", search_depth=2)
    dialog.send_keys(circuit)
    dialog.send_keys("{ENTER}")
    time.sleep(1.5)


def run_simulation():
    power = windows.find_window(r"regex:LTspice - \[pmos-switch-circuit.*\]", search_depth=2)
    power.set_focus()
    time.sleep(1)
    power.find('path:1|1|7').click() # Run simulation (From Quien)
    time.sleep(3)

    power.send_keys("{Ctrl}l")
    time.sleep(2)



def read_voltage_from_log():
    log_window = windows.find_window(
        "regex:SPICE Output Log.*pmos-switch-circuit.log",
        search_depth=3
    )

    log_window.set_focus()
    log_window.send_keys("{CTRL}a")
    log_window.send_keys("{CTRL}c")
    log_window.send_keys("{ESC}")
    time.sleep(0.5)


def close():
    # Fix 1: Remove brackets from regex - match actual title
    power = windows.find_window(r"regex:LTspice - pmos-switch-circuit.*", search_depth=2)
    power.set_focus()
    time.sleep(0.5)
    
    # Fix 2: Correct name locator syntax (no space)
    file_menu = power.find("name:File")  
    file_menu.click()
    time.sleep(0.5)
    
    # Click Close (appears after File menu opens)
    close_btn = power.find("name:Close")  
    close_btn.click()
    time.sleep(1)

def close_LTspice():
    power= windows.find_window("name:LTspice", timeout=20)
    power.set_focus()
    time.sleep(0.5)
    file= power.find("name:File") 
    file.click()
    time.sleep(1)
    exit= power.find("name:Exit")
    exit.click()
