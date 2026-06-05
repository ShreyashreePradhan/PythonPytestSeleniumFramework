
import pytest

from pages.login_page import Login_page

@pytest.mark.parametrize('username,password',[('standard_user','secret_sauce'),('standard_user2','secret_sauce2')])
def test_login(driver, username, password):
    login_obj = Login_page(driver)
    login_obj.login(username,password)
