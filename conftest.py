
from selenium import webdriver
import pytest
from time import time
from utilities.configreader import read_config
 

# @pytest.fixture(params=["chrome", "firefox"])
@pytest.fixture
def driver(request):
    '''
    browser = request.param
    if browser.lower() == "chrome":
        opts = webdriver.ChromeOptions()
        opts.add_experimental_option('detach',True)
        # opts.add_argument('--headless')
        driver = webdriver.Chrome(options=opts)

    elif browser.lower() == "firefox":
        driver = webdriver.Firefox()

    else:
        raise ValueError(
            f"Browser {browser} not supported"
        )
'''
#---------------------------------------------

    browser = request.config.getoption("--browser")
    #reads browser value from command line argument passed while executing pytest command
    # browser = read_config("EXECUTION", "BROWSER") 
    # #reads browser value from config.ini file
    if browser.lower() == "chrome":
        opts = webdriver.ChromeOptions()
        opts.add_experimental_option('detach',True)
        # opts.add_argument('--headless')
        driver = webdriver.Chrome(options=opts)


    elif browser.lower() == "firefox":
        driver = webdriver.Firefox()

    elif browser.lower() == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError(
            f"Browser {browser} not supported"
        )

    # driver.get('https://www.saucedemo.com/')
    driver.get(read_config("ENV", "BASE_URL"))
    driver.maximize_window()

    yield driver
    driver.quit()

def pytest_addoption(parser):
    parser.addoption("--browser",action="store",
        default="chrome",
        help="Browser name")


'''
headless = read_config("EXECUTION", "HEADLESS").strip().lower() in ("true", "1", "yes")

if browser.lower() == "chrome":
    opts = webdriver.ChromeOptions()
    if headless:
        opts.add_argument("--headless=new")
    driver = webdriver.Chrome(options=opts)

elif browser.lower() == "firefox":
    opts = webdriver.FirefoxOptions()
    if headless:
        opts.headless = True
    driver = webdriver.Firefox(options=opts)

elif browser.lower() == "edge":
    opts = webdriver.EdgeOptions()
    if headless:
        opts.add_argument("--headless=new")
    driver = webdriver.Edge(options=opts)
'''

  

