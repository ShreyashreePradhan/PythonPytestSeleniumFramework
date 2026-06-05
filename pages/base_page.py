

class Base_class:
    
    def __init__(self,driver):
        self.driver = driver

    def click_on_element(self,element):
        self.driver.find_element('id',element).click()

    def enter_into_element(self, element, text):
        self.driver.find_element('id',element).send_keys(text)

    def get_element(self):
        pass

    def get_elements():
        pass
