from robocorp.tasks import task
from robocorp import browser
from RPA.Excel.Files import Files

@task
def kirja_store():
    browser.configure(slowmo=500)
    open_website()
    titles,prices=collect_data()
    save_in_excel(titles,prices)

def open_website():
    #1 Open the website (as in the music challenge, but here there is no password, so direct access)
    browser.goto("https://fspacheco.github.io/rpa-challenge/kirjakauppa-ok.html")

def collect_data():
    #2 To collect the titles and prices, we need to find locators in the page.
    page= browser.page()

    #locate and create list with book titles
    locator_titles=page.locator("div.kirjan-nimi").all()
    """loc1=locator_titles[0].text_content()
    print(loc1)"""

    kirja_titles=[]
    for loc in locator_titles:
        kirja_titles.append(loc.text_content())
    
    #locate and create list with book_prices
    #list for book_prices

    locator_prices=page.locator("div.hinta").all()
    kirja_prices=[]
    for loc1 in locator_prices:
        kirja_prices.append(float(loc1.text_content().replace("$","")))

    return kirja_titles,kirja_prices

def save_in_excel(titles,prices):
    excel=Files()
    excel.create_workbook(path="./output/krija.xlsx",fmt="xlsx", sheet_name="Kirijan")
    excel.append_rows_to_worksheet([("Title","Price")])
    for t,p in zip(titles,prices):
        excel.append_rows_to_worksheet([(t,p)])
    excel.auto_size_columns("A",width=find_biggest_len(titles))
    excel.save_workbook()
    excel.close_workbook()

def find_biggest_len(a_list):
    biggest=0  
    for j in a_list:
        if len(j)>biggest:
            biggest=len(j)
    return biggest










