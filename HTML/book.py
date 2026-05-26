from robocorp.tasks import task
from robocorp import browser
from RPA.Excel.Files import Files

@task
def book_store():
    browser.configure(slowmo=500)
    open_website()
    titles,prices=collect_data()
    save_in_excel(titles,prices)

def open_website():
    #1 Open the website (as in the music challenge, but here there is no password, so direct access)
    browser.goto("https://fspacheco.github.io/rpa-challenge/bookstore.html")

def collect_data():
    #2 To collect the titles and prices, we need to find locators in the page.
    page= browser.page()

    #locate and create list with book titles
    locator_titles=page.locator("div.book-title").all()
    """loc1=locator_titles[0].text_content()
    print(loc1)"""

    book_titles=[]
    for loc in locator_titles:
        book_titles.append(loc.text_content())
    
    #locate and create list with book_prices
    #list for book_prices

    locator_prices=page.locator("div.book-price").all()
    book_prices=[]
    for loc1 in locator_prices:
        book_prices.append(float(loc1.text_content().replace("$","")))

    return book_titles,book_prices

def save_in_excel(titles,prices):
    excel = Files()
    excel.create_workbook(path="./output/books.xlsx", fmt="xlsx", sheet_name="Books")
    
    excel.append_rows_to_worksheet([("Title", "Price")])

 
    for t, p in zip(titles, prices):
        excel.append_rows_to_worksheet([(t, p)])

    excel.auto_size_columns("A",width=find_biggest_len(titles))

    lowest_price = min(prices)
    row_number = prices.index(lowest_price) + 2
    excel.set_styles(f"B{row_number}", cell_fill="lightgreen")



    excel.save_workbook()
    excel.close_workbook()

def find_biggest_len(a_list):
    biggest=0  
    for j in a_list:
        if len(j)>biggest:
            biggest=len(j)
    return biggest