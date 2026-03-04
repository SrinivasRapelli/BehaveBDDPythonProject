import wait
from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@given('I launch chrome browser')
def launchBrowser(context):
    context.driver = webdriver.Chrome()


@when('naviagte to demo website')
def openUrl(context):
    context.driver.get('https://dev.d36i9dbopvz3hg.amplifyapp.com/login')
    context.driver.maximize_window()


@when('Enter email "{email}" and password "{password}"')
def step_impl(context, email, password):
    context.driver.find_element(By.ID, 'email').send_keys(email)
    context.driver.find_element(By.ID, 'password').send_keys(password)




@when('click on Login button')
def clickOnLoginBtn(context):
    context.driver.find_element(By.XPATH, "//*[text()='Login']").click()

@then('User must succesfully login to the dashboard')
def verifyTheDashboardPage(context):

   try:
     wait = WebDriverWait(context.driver, 30)
     element = wait.until(
         EC.visibility_of_element_located(
             (By.XPATH, "//p[contains(text(),'Ready to take your first Owlstep?')]")
         )
     )
     text = element.text
   except:
       context.driver.close()
       assert False, "Test Failed"

   if text=="Ready to take your first Owlstep?":
       context.driver.close()
       assert True, "Test Passed"
