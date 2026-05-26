from robocorp.tasks import task
from robocorp import browser
from RPA.Excel.Files import Files

@task
def suomalainen():
    # calling all functions
    browser.configure(slowmo=1000)
    open_website()
    cookie_accpet()
    search()
    collect_data()

    titles,prices=collect_data()
    save(titles,prices)
    screeshot()


def open_website():
    browser.goto("https://www.suomalainen.com/")

def cookie_accpet():
    page=browser.page()
    page.wait_for_selector("div.coi-button-group")
    page.click("button[class='coi-banner__accept']")

def search():
    page = browser.page()
    page.fill("#header-nav-search", "Snake")
    page.click("button[type='submit']")


def collect_data():
    page= browser.page()
    page.wait_for_selector("p.ais-hit--title")
    locator_titles=page.locator("p.ais-hit--title").all_text_contents()
    book_titles=[]
    for loc in locator_titles:
        book_titles.append(loc.strip())
    page.wait_for_selector("p.ais-hit--price")
    locator_prices=page.locator("p.ais-hit--price").all_text_contents()
    book_prices=[]
    for loc1 in locator_prices:
        book_prices.append(float(loc1.replace("€","")))


    return book_titles,book_prices

def save(titles,prices):
    excel = Files()
    excel.create_workbook(path="./output/hey.xlsx", fmt="xlsx",sheet_name="hey")
    excel.append_rows_to_worksheet([("Title","Price")])
    for t,p in zip(titles,prices):
        excel.append_rows_to_worksheet([(t,p)])

    excel.auto_size_columns("A",width=biggest_len(titles))
    lowest_price = min(prices)
    for i in range(len(prices)):
        if prices[i] == lowest_price:
            excel.set_styles(f"B{i + 2}", cell_fill="lightgreen")

    excel.save_workbook()
    excel.close_workbook()

def biggest_len(l_list):
    biggest=0  
    for j in l_list:
        if len(j)>biggest:
            biggest=len(j)
    return biggest


def screeshot():
    page = browser.page()
    select= page.locator("div.ais-Hits")
    select.screenshot(path="output/file.png")