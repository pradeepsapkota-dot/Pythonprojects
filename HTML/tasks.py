from robocorp.tasks import task
from robocorp import windows, browser
from RPA.Desktop import Desktop
import time
import re
import os
import json
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


desktop = windows.desktop()
clipboard = Desktop()


LTspice = r"C:\Program Files\ADI\LTspice\LTspice.exe"
circuit = r"C:\Users\prade\Documents\LTspice\pmos-switch-circuit-A.asc"
BOM_OUTPUT = r"C:\Users\prade\Desktop\HTML\bom.txt"
CONFIG_PATH = r"C:\Users\prade\Desktop\HTML\config.json"
VOLTAGE_THRESHOLD = 1.0


# =========================
# JSON CONFIG FUNCTION
# =========================
def json_function():
    with open(CONFIG_PATH, 'r') as f:
        return json.load(f)




# =========================
# MAIN TASK
# =========================
@task
def runLTspice():
    print("LTspice → Odoo MRP Automation STARTED")

    try:
        validate_local_files()
        print("Files validated.")

        print("Starting LTspice simulation...")
        open_LTspice()
        open_circuit()

        if not run_simulation_and_validate():
            print("Voltage out of range — skipping Odoo.")
            return

        print("LTspice simulation passed.")

        print("Generating BOM...")
        generate_bom()
        bom_text = clipboard.get_clipboard_value()

        if not is_bom_text(bom_text):
            fail_gracefully("Clipboard does not contain BOM data")

        bom_data = parse_bom_to_structured_list(bom_text)
        save_bom(bom_data)
        print(f"BOM extracted: {len(bom_data)} components")

        print("Starting Odoo automation...")
        odoo_run(bom_data)
        print("Full success: LTSpice → BOM → Odoo MRP")

    except Exception as e:
        fail_gracefully("Automation failed unexpectedly", e)
    finally:
        safe_cleanup()
        print("Automation COMPLETED")


# =========================
# PART A – LTSpice
# =========================
def open_LTspice():
    try:
        desktop.windows_run(LTspice)
        l = windows.find_window("name:LTspice", timeout=20)
        l.set_window_pos(0, 0, desktop.width, desktop.height)
        print("LTSpice launched.")
    except Exception as e:
        fail_gracefully("Failed to launch LTSpice", e)


def open_circuit():
    win = windows.find_window("name:LTspice")
    win.send_keys("{CTRL}o")
    time.sleep(0.5)
    dialog = windows.find_window("regex:.*Open.*", search_depth=2)
    dialog.send_keys(circuit)
    dialog.send_keys("{ENTER}")
    time.sleep(1.5)


def run_simulation_and_validate():
    power = windows.find_window(r"regex:LTspice - \[pmos-switch-circuit-A.*\]", search_depth=2)
    power.set_focus()
    time.sleep(1.0)
    power.find('path:1|1|7').click()
    time.sleep(3)
    power.send_keys("{Ctrl}l")
    time.sleep(2)

    voltage = read_voltage_from_log()
    return validate_voltage(voltage)


def read_voltage_from_log():
    log_window = windows.find_window("regex:SPICE Output Log.*pmos-switch-circuit-A.log", search_depth=3)
    log_window.set_focus()
    log_window.send_keys("{CTRL}a")
    log_window.send_keys("{CTRL}c")
    log_window.send_keys("{ESC}")
    time.sleep(0.5)

    log_text = clipboard.get_clipboard_value()
    match = re.search(r"MAX\(V\([^)]+\)\)\s*=\s*([-+]?[0-9]*\.?[0-9]+)", log_text, re.IGNORECASE) #To read the Voltage 

    if not match:
        raise RuntimeError("Voltage value not found in SPICE log")

    voltage = float(match.group(1))
    print(f"Measured voltage: {voltage} V")
    return voltage


def validate_voltage(voltage):
    if voltage < VOLTAGE_THRESHOLD:
        print(f"Voltage {voltage}V < {VOLTAGE_THRESHOLD}V threshold.")
        return False
    print("Voltage within range.")
    return True


def generate_bom():
    win = windows.find_window(r"regex:LTspice - pmos-switch-circuit-A", search_depth=3)
    win.set_focus()
    time.sleep(1)
    menu = win.find("name:View")
    menu.click()
    bom_item = win.find("name:Bill of Materials")
    bom_item.click()
    win.send_keys("p")
    time.sleep(1)

def close():
    power = windows.find_window(r"regex:LTspice - pmos-switch-circuit.*", search_depth=2)
    power.set_focus()
    time.sleep(0.5)
    
    file_menu = power.find("name:File")  
    file_menu.click()
    time.sleep(0.5)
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


# =========================
# PART B – BOM DATA HANDLING
# =========================
def is_bom_text(text):
    # Check if text contains component labels like R1, C2, L3, etc.
    return bool(re.search(r"\b[RCLMDQ]\d+\b", text))


def parse_bom_to_structured_list(bom_text):
    all_lines = bom_text.splitlines()
    lines = []  # Create an empty list to store cleaned lines

    for line in all_lines:        # Go through each line from the original list
        clean_line = line.strip() # Remove spaces and newlines at start and end
        if clean_line != "":      # Only keep lines that are not empty
            lines.append(clean_line)  # Add the cleaned line to the new list

    lines = lines[2:-1]

    bom_data = []
    for line in lines:
        # Split by tab first; if no tab, split by space
        if '\t' in line:
            cols = line.split('\t')
        else:
            cols = line.split()

        # Make sure there are at least two items before using them
        if len(cols) >= 2:
            part_number = cols[0]        # e.g., R1
            manufacturer = cols[1]       # e.g., Vishay

            item = {
                "manufacturer": manufacturer,
                "part_number": part_number
            }

            print(item)  # Optional: See what’s being extracted

        bom_data.append(item)
    return bom_data


def save_bom(bom_data):
    os.makedirs(os.path.dirname(BOM_OUTPUT), exist_ok=True)
    with open(BOM_OUTPUT, "w", encoding="utf-8") as f:
        for item in bom_data:
            f.write(f"{item['manufacturer']}\t{item['part_number']}\n")
    print(f"BOM saved to: {BOM_OUTPUT}")


# =========================
# PART C – ODOO
# =========================
def odoo_run(bom_data):
    try:
        print("Logging into Odoo...")
        open_login_odoo()
        print("Odoo login successful.")

        print("Creating product...")
        add_product()
        print("Product created.")

        print("Creating BOM...")
        add_BOM(bom_data)
        print("BOM created.")

        print("Creating Manufacturing Order...")
        add_manufacturing_order()
        print("Manufacturing Order created.")
    except Exception as e:
        print(f"Odoo workflow failed: {e}")
        raise


def open_login_odoo():
    config = json_function()
    try:
        browser.goto(config["odoo_url"])
        page = browser.page()
        page.fill('#login', config["odoo_user"])
        page.fill('#password', config["odoo_pass"])
        time.sleep(1)
        page.click("button:text('Log in')")
        page.wait_for_selector("#result_app_4", timeout=20000)
    except PlaywrightTimeoutError as e:
        fail_gracefully("Odoo login failed: dashboard timeout. Check URL/creds.", e)
    except Exception as e:
        fail_gracefully("Odoo login failed", e)


def add_product():
    config = json_function()
    page = browser.page()
    page.locator("#result_app_4").click()
    page.wait_for_selector("button.fw-normal:nth-child(4) > span:nth-child(1)")
    page.locator("button.fw-normal:nth-child(4) > span:nth-child(1)").click()
    page.locator(".o_popover > a:nth-child(1)").click()
    page.locator("button:text('New')").click()
    page.locator("#name_0").fill(config["circuit_a_name"])
    page.locator(".o_form_button_save").click()


def add_BOM(bom_data):
    config = json_function()
    page = browser.page()
    page.locator(".o_menu_brand").click()
    page.wait_for_selector("#result_app_4")
    page.locator("#result_app_4").click()
    page.wait_for_selector("button.fw-normal:nth-child(4) > span:nth-child(1)")
    page.locator("button.fw-normal:nth-child(4) > span:nth-child(1)").click()
    page.locator("a.o-dropdown-item:nth-child(2)").click()

    page.locator("button:text('New')").click()
    page.locator("#product_tmpl_id_0").fill(config["circuit_a_name"])
    desktop.send_keys("{Enter}")

    for item in bom_data:
        print(f"Adding BOM line: {item['part_number']} ({item['manufacturer']})")
        page.locator(".o_field_x2many_list_row_add > a").click()
        time.sleep(1)
        desktop.send_keys(item["part_number"])
        desktop.send_keys("{Enter}")

    page.locator(".o_form_button_save").click()
    print("BOM saved with all components.")


def add_manufacturing_order():
    config = json_function()
    page = browser.page()

    page.locator("button.fw-normal:nth-child(2)").click()
    page.locator("a:text('Manufacturing Orders')").click()
    time.sleep(2)

    page.locator("button.o_list_button_add").click()
    time.sleep(3)

    page.locator("input.o-autocomplete--input").first.fill(config["circuit_a_name"])
    desktop.send_keys("{Enter}")
    time.sleep(2)

    page.locator("#product_qty_0").fill(config["quantity_to_manufacture_A"])
    page.locator(".o_form_button_save").click()
    page.screenshot(path=".output\\manufacturing_order.png")
    print("Manufacturing Order screenshot saved.")



# =========================
# Part - D ERROR HANDLING + CLEANUP
# =========================
def validate_local_files():
    if not os.path.exists(CONFIG_PATH):
        fail_gracefully(f"Config file not found: {CONFIG_PATH}")
    if not os.path.exists(LTspice):
        fail_gracefully(f"LTSpice executable not found: {LTspice}")
    if not os.path.exists(circuit):
        fail_gracefully(f"Circuit file not found: {circuit}")


def odoo_logout():
    try:
        page = browser.page()
        if not page:
            print("Browser page not available — cannot perform logout.")
            return

        try:
            page.locator("button.o_user_menu").click(timeout=5000)
            print("Clicked user menu button")
        except Exception:
            try:
                page.locator(".o_user_menu").click(timeout=5000)
                print("Clicked user menu with alternative selector")
            except Exception as e:
                print(f"Could not click user menu: {e}")
                return

        time.sleep(1)
        logout_clicked = False

        try:
            page.locator("a[data-menu='logout']").click(timeout=5000)
            logout_clicked = True
            print("Clicked logout link using data-menu attribute")
        except Exception:
            pass

        if not logout_clicked:
            try:
                page.locator("a[href*='logout']").click(timeout=5000)
                logout_clicked = True
                print("Clicked logout link using href attribute")
            except Exception:
                pass

        if not logout_clicked:
            try:
                page.locator(".o-dropdown-item:has-text('Log out')").click(timeout=5000)
                logout_clicked = True
                print("Clicked logout link using text content selector")
            except Exception:
                pass

        if not logout_clicked:
            try:
                page.locator("xpath=//a[contains(@class, 'o-dropdown-item') and contains(text(), 'Log out')]").click(timeout=5000)
                logout_clicked = True
                print("Clicked logout link using XPath")
            except Exception:
                pass

        if logout_clicked:
            print("Odoo logged out successfully.")
        else:
            print("Could not log out from Odoo.")

    except Exception as e:
        print(f"Error during logout: {e}")


def safe_cleanup(close_ltspice=True, logout_odoo=True):
    print("Running cleanup...")
    if logout_odoo:
        odoo_logout()
    if close_ltspice:
        close()
        close_LTspice()


def fail_gracefully(message, exc=None):
    if exc:
        print(f"Error: {message} | Details: {exc}")
    else:
        print(f"Error: {message}")
    safe_cleanup(close_ltspice=True, logout_odoo=True)
    raise RuntimeError(message)
