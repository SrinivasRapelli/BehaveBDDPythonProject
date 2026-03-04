#from behave import given, when, then
from behave  import *
from selenium import webdriver
from selenium.webdriver.common.by import By


@given('launch chrome browser')
def launchBrowser(context):
    context.driver = webdriver.Chrome()


@when(u'open demo webiste')
def openLoginPage(context):
    context.driver.get('https://dev.d36i9dbopvz3hg.amplifyapp.com/login')
    context.driver.maximize_window()

@then('verify the logo of webiste')
def verifyLogo(context):
    logo = context.driver.find_element(By.XPATH,"/html/body/div/nav/div/div/div[1]/a/img")
    status = logo.is_displayed()
    assert status is True

@then('close the browser')
def closeBrowser(context):
   context.driver.close()