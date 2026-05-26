from robocorp.tasks import task
from robocorp import windows

desktop = windows.desktop()
@task
def calc_and_notepad():
    calc = open_calculator()
    do_calculation(calc,"2+7")
    copy_result(calc)
    notepad = open_notepad()
    paste_result(notepad)

def open_calculator():
    desktop.windows_run("calc.exe")
    calc= windows.find_window("name:Calculator" "search_depth=2")
    calc.set_window_pos(0, 0, desktop.width/2, desktop.height)
    return calc

def do_calculation(calc,operation):
    calc.send_keys(operation+"=")

def copy_result(app):
    app.send_keys("{Ctrl}c")

def open_notepad():
    desktop.windows_run("notepad.exe")
    notepad = windows.find_window("regex:.*Notepad")
    notepad.set_window_pos(desktop.width/2, 0, desktop.width/2, desktop.height)
    return notepad


def paste_result(app):
    app.send_keys("{Ctrl}v")