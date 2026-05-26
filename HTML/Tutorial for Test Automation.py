from robocorp.tasks import task
from robocorp import browser
from RPA.Excel.Files import Files
from robocorp import log 

@task
def test():
    open_website()
    check_cart()
    check_sort()
    check_search()

def open_website():
    browser.goto("https://fspacheco.github.io/rpa-challenge/kirjakauppa.html")

def check_cart():

    page=browser.page()
    page.locator('#booksContainer > div:nth-child(1)>button').click()
    cart_items=page.locator('#cart-info >span').text_content()

    if cart_items == 1:
        log.console_message(f'PASS: cart OK\n','task_name')
    else:
        log.console_message(f'FAIL: cart{cart_items} when expected 1\n','error')    
        
        
    page.screenshot(path='output/screenshot.png')

def check_sort():
    page=browser.page()
    page.locator('#sortSelect').select_option('price')
    _,prices=collect_data()
    if prices==sorted(prices):
        log.console_message(f'PASS: sort by price OK\n','task_name')
    else:
        log.console_message(f'FAIL: sort by price is wrong :{prices}\n','error')  


def check_search():
    page=browser.page()
    search_keyword='python'
    page.locator('#searchInput').fill('search_keyword')
    visible_title=page.locator('.esine:visible').all()
    visible_title=[]
    for item in visible_title:
        visible_title.append(item.locator('.kirjan-nimi').text_content())
    if visible_title==['Python for Beginners']:
        log.console_message(f'PASS: search is OK\n','task_name')
    else:
        log.console_message(f'FAIL: search for"{search_keyword}" is wrong: {visible_title}\n','error') 

def collect_data():
    #2 To collect the titles and prices, we need to find locators in the page.
    page= browser.page()

    #locate and create list with book titles
    locator_titles=page.locator("div.kirjan-nimi").all()
    """loc1=locator_titles[0].text_content()
    print(loc1)"""

    book_titles=[]
    for loc in locator_titles:
        book_titles.append(loc.text_content())
    
    #locate and create list with book_prices
    #list for book_prices

    locator_prices=page.locator("div.hinta").all()
    book_prices=[]
    for loc1 in locator_prices:
        book_prices.append(float(loc1.text_content().replace("$","")))

    return book_titles,book_prices
