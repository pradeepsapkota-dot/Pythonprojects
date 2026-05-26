from robocorp.tasks import task
from robocorp import windows
import time

circuit = r"C:\Users\prade\Documents\LTspice\pmos-switch-circuit.asc"
ltspice_exe = r"C:\Program Files\ADI\LTspice\LTspice.exe"
desktop = windows.Desktop()


@task
def main():
    desktop.windows_run(ltspice_exe)
    time.sleep(1)

    open_circuit(circuit)
    run_simulation()
    time.sleep(2)

    screenshot()
    copylog()


def open_circuit(circuit):
    lt = windows.find_window("regex:LTspice.*", search_depth=5)
    lt.send_keys("{Ctrl}o")

    dlg = windows.find_window("regex:.*Open.*", search_depth=5)
    dlg.send_keys(circuit)
    time.sleep(0.1)
    dlg.send_keys("{Enter}")


def run_simulation():
    # LTspice window NEVER shows ".asc" in title
    lt = windows.find_window(r"regex:LTspice - \[.*\]", search_depth=8)

    lt.send_keys('{Alt}r')

    lt.send_keys("{Ctrl}l")  # Open Log
    time.sleep(1)
"""    # More reliable than Alt+R
    lt.send_keys("%s")     # Alt + S
    time.sleep(0.2)
    lt.send_keys("r")      # Run
    time.sleep(1)"""

def screenshot():
    lt = windows.find_window(r"regex:LTspice - \[.*\]", search_depth=8)
    lt.screenshot("screenshot.png")


def copylog():
    log_win = windows.find_window("regex:.*Log.*", search_depth=10)

    log_win.send_keys("{Ctrl}a")
    time.sleep(0.1)
    log_win.send_keys("{Ctrl}c")
    time.sleep(0.1)

    desktop.windows_run("notepad.exe")
    note = windows.find_window("regex:.*Notepad.*", search_depth=5)
    note.send_keys("{Ctrl}v")
