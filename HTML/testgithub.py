from robocorp.tasks import task
from robocorp import browser 
from robocorp import log

#Different version of website
URL1="https://fspacheco.github.io/rpa-challenge/factory-inventory-system-v1.html"
URL2="https://fspacheco.github.io/rpa-challenge/factory-inventory-system-v2.html"
URL3="https://fspacheco.github.io/rpa-challenge/factory-inventory-system-v3.html"


@task
#Testing version 1 website
def test_version_1():
    run(URL1,"V1")

@task
#Testing version 2 website
def test_version_2():
    run(URL2,"V2")

@task
#Testing version  website
def test_version_3():
    run(URL3,"V3")
#Running the website
def run(url,version):
    """ Data to enter in the form"""
    page = open_website(url)
    item1={
        "name":"Hydraulic Pump",
        "qty":"100",
        "batch" : "2025-1",
        "location": "Shelf 2",
        "threshold":"50"
    }

    item2={
        "name":"Nails",
        "qty" : "1000",
        "batch" : "2025-2",
        "location" : "Bin 3",
        "threshold" : "4000"
    }

    item3={
        "name":"Screwdriver",
        "qty" : "10",
        "batch": "2025-4",
        "location" : "Shelf 4",
        "threshold" : "3"
    }
#Filling in the form
    fill_items(page,item1)
    fill_items(page,item2)
#Testing functions
    test_view_items(page,version,item1,item2)
    test_add_vaild_items(page,version,item3)
    test_batch_number_unique(page, version, item3)
    test_update_item(page,version,item2)
    test_delete_item(page,version,item1)
    test_low_stock(page,version,item2)
    test_not_low_stock(page,version,item3)
    test_dashboard_total_items(page,version)
    test_dashboard_low_stock(page,version)
    test_search_exact(page,version,item2)
    test_search_partial(page,version,item1)
    test_search_case_insensitive(page,version,item3)

#Open the website
def open_website(url):
    browser.configure(slowmo=10)
    browser.goto(url)
    page= browser.page()
    page.evaluate("localStorage.clear()")#clearing the information that was stored before
    page.reload()
    return page
#Filling the data
def fill_items(page,item):
    page.fill("#partName",item["name"])
    page.fill("#quantity",item["qty"])
    page.fill("#batchNumber",item["batch"])
    page.fill("#location",item["location"])
    page.fill("#reorderThreshold",item["threshold"])
    page.click("button:text('Add Item')")
    page.wait_for_timeout(150)
#Row Finder
def find_row_batch(page,batch_number):
    rows = page.locator("tbody tr").all()
    for row in rows:
        if batch_number in row.text_content():
            return row
    return None


# Logging helpers
def passed(version,test_name):
    log.console_message(f"{version}: PASS - {test_name}\n","task_name")

def failed(version,test_name,info=""):
    log.console_message(f"{version}: FAIL - {test_name} {info}\n","error")


#1 View items
def test_view_items(page,version,item1,item2):
    rowA=find_row_batch(page, item1["batch"])
    rowB=find_row_batch(page, item2["batch"])

    if rowA and item1["name"] in rowA.text_content() and rowB:
        passed(version, "View items in table")
    else:
        failed(version, "View items in table", "(items missing)")


#2 Add valid items
def test_add_vaild_items(page,version,item3):
    fill_items(page,item3)
    row=find_row_batch(page,item3["batch"])
    if row:
        passed(version, "Add item with valid quantities")
    else:
        failed(version, "Add item with valid quantities")


#3 Batch number unique
def test_batch_number_unique(page,version,item3):
    fill_items(page,{
        "name":"Test",
        "qty" : "100",
        "batch": item3["batch"],
        "location" : "shelf 3",
        "threshold" : "5"
    })

    rows=page.locator("tbody tr").all()
    matches = []
    for r in rows:
        if item3["batch"] in r.text_content():
            matches.append(r)


    if len(matches) == 1:
        passed(version, "Batch numbers must be unique")
    else:
        failed(version, "Batch numbers must be unique", f"(found {len(matches)} same)")


#4 Update item
def test_update_item(page, version, item2):
    row = find_row_batch(page, item2["batch"])
    if not row:
        failed(version, "Update quantity", "(row not found)")
        return

    new_qty="500"

    try:
        update_input = row.locator("input[id^='updateQty-']")
        update_input.fill(new_qty)

        update_button = row.locator(".btn-update")
        update_button.click()

        page.wait_for_timeout(300)
    except:
        failed(version,"Update quantity","(edit/update failed)")
        return

    row_after = find_row_batch(page,item2["batch"])

    if new_qty in row_after.text_content():
        passed(version,"Update quantity")
    else:
        failed(version, "Update quantity", "(value not updated)")


#5 Delete item
def test_delete_item(page,version,item1):
    row=find_row_batch(page,item1["batch"])
    if not row:
        failed(version,"Delete item","(row not found)")
        return

    try:
        page.wait_for_selector(".btn-delete")
        delete_button=row.locator("button:text('Delete')")
        delete_button.click()
        page.wait_for_timeout(200)
    except:
        failed(version,"Delete item","(delete button missing)")
        return

    if find_row_batch(page,item1["batch"]) is None:
        passed(version,"Delete item")
    else:
        failed(version,"Delete item","(still exists)")


#6 Low stock
def test_low_stock(page,version,item2):
    row = find_row_batch(page,item2["batch"])
    if not row:
        failed(version, "Low stock test", "(row not found)")
        return
    
    text = row.text_content().upper()

    if "LOW STOCK" in text:
        passed(version,"Low stock when qty <= threshold")
    else:
        failed(version,"Low stock when qty <= threshold")


#7 Not low stock
def test_not_low_stock(page,version,item3):
    row = find_row_batch(page,item3["batch"])
    if not row:
        failed(version, "No low stock test", "(row not found)")
        return
    
    text = row.text_content().upper()

    if "LOW STOCK" not in text:
        passed(version,"No low stock when qty > threshold")
    else:
        failed(version,"No low stock when qty > threshold")


#8 Dashboard total items
def test_dashboard_total_items(page, version):
    table_rows = page.locator("tbody tr").count()
    number = page.locator("#totalItems").inner_text().strip()

    if str(table_rows) == number:
        passed(version, "Dashboard total item count")
    else:
        failed(version, "Dashboard total item count", f"(UI={number}, actual={table_rows})")


#9 Dashboard low stock
def test_dashboard_low_stock(page,version):
    rows = page.locator("tbody tr")
    row_count = rows.count()

    actual_low=0
    for i in range(row_count):
        if "LOW STOCK" in rows.nth(i).inner_text().upper():
            actual_low+=1

    ui_value = page.locator("#lowStockItems").inner_text().strip()

    if str(actual_low) == ui_value:
        passed(version,"Dashboard low stock count")
    else:
        failed(version,"Dashboard low stock count",f"(UI={ui_value}, actual={actual_low})")


#10 Search exact
def test_search_exact(page,version,item):
    page.fill("#searchInput","")  
    page.fill("#searchInput",item["name"])

    row=page.locator("tbody tr").count()
    if row == 1:
        passed(version,"Search exact match")
    else:
        failed(version, "Search exact match", f"(Found {row} rows)")

#11 Partial Search
def test_search_partial(page, version, item):
    keyword = item["name"][:3]  #first 3 letters
    page.fill("#searchInput", "")
    page.fill("#searchInput", keyword)

    rows = page.locator("tbody tr").all()

    # Must contain the correct item
    found = False
    for row in rows:
        text = row.text_content()
        if item["name"] in text:
            found = True
            break


    if found:
        passed(version, "Search partial match")
    else:
        failed(version, "Search partial match")

#12 Search case-insensitive
def test_search_case_insensitive(page, version, item):
    search = item["name"].upper()
    page.fill("#searchInput", "")
    page.fill("#searchInput", search)

    rows = page.locator("tbody tr").all()

    # Must match the item ignoring case
    found=False
    for row in rows:
        text= row.text_content().lower()
        if item["name"].lower() in text:
            found = True
            break
    if found:
        passed(version, "Search case-insensitive")
    else:
        failed(version, "Search case-insensitive")