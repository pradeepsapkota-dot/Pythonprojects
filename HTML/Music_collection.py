from robocorp.tasks import task
from robocorp import browser
from RPA.HTTP import HTTP
from RPA.Excel.Files import Files
from RPA.PDF import PDF

@task
def robot_spare_bin_python():
    """Insert the sales data for the week and export it as a PDF"""
    browser.configure(
        slowmo=500,
    )
    open_the_intranet_website()
    login()
    download_excel_file()
    fill_form_with_excel_data()
    collect_results()
    export_as_pdf()


def open_the_intranet_website():
    """Navigates to the given URL"""
    browser.goto("https://fspacheco.github.io/rpa-challenge/music-collection.html")


def login():
    """Fills in the login form and clicks the 'Log in' button"""
    page = browser.page()
    page.fill("#username", "student")
    page.fill("#password", "rpa@hamk")
    page.click("button:text('Login')")

def download_excel_file():
    """Downloads excel file from the given URL"""
    http = HTTP()
    http.download(
        url="https://fspacheco.github.io/rpa-challenge/assets/music-collection-sample.xlsx",
        overwrite=True,
        target_file="music-collection-sample.xlsx"  #The excel file
    )



def fill_and_submit_sales_form(music):
    """Fills in the sales data and clicks the 'Add to Collection' button"""
    page = browser.page()
            #id from website , File name
    page.fill("#artist",music["Artist"])
    page.fill("#album", music["Album"])
    page.fill("#year", str(music["Release Year"]))
    page.select_option("#format",music["Format"])
    page.select_option("#condition", music["Condition"])
    page.click("id=addToCollection")

def fill_form_with_excel_data():
    """Reads data from excel and fills in the sales form"""
    excel = Files()
    excel.open_workbook("music-collection-sample.xlsx")
    worksheet = excel.read_worksheet_as_table(name="music-collection", header=True)  #name of the sheet
    excel.close_workbook()
    
    for row in worksheet:
        fill_and_submit_sales_form(row)

def collect_results():
    """Takes a screenshot of the page"""
    page = browser.page()
    selection = page.locator("#filledData")
    selection.screenshot(path="output/music_summary.png")

def export_as_pdf():
    """Exporting the data into PDF"""
    page = browser.page()
    music_result_html = page.locator("#filledData").inner_html()
    pdf = PDF()
    pdf.html_to_pdf(music_result_html, "output/music_collected.pdf")


