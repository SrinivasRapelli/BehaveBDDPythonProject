Feature: DemoWeb Login

  Background: common steps   #for duplicate steps we can give them in background
    Given I launch chrome browser
    When naviagte to demo website

  Scenario: Login to demo app with valid credentails
    And Enter email "srinibackup13@gmail.com" and password "000000"
    And click on Login button
    Then User must succesfully login to the dashboard


  Scenario Outline:  Login to demo app with multi credentails
    And Enter email "<email>" and password "<password>"
    And click on Login button
    Then User must succesfully login to the dashboard

    Examples:
      | email | password  |
      | srinibackup13@gmail.com | 000000  |
      | srinibackup13@gmail.com | 0000000  |

