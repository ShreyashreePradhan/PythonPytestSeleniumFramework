
from pages.base_page import Base_class

class Login_page(Base_class):

    user_name_id='user-name'
    password_id='password'
    submit_button_id='login-button'

    def login(self, username, password):
        self.enter_into_element(self.user_name_id, username)
        self.enter_into_element(self.password_id, password)
        self.click_on_element(self.submit_button_id)
      