# SauceDemo Test Automation Framework (Python + Selenium + Pytest)
## Overview
An automated UI test framework built using Python, Selenium WebDriver, and Pytest following the Page Object Model (POM)design pattern.

## Features
- **Page Object Model (POM):** Moduler structure separating page locators and test logic.
- **Data-Driven Testing:** Parameterized login scenarios reading from CSV ('data/login-data-csv').
- **Logging:** Execution logs stored in 'logs/test_execution.log'.
- **HTML Reporting:** Generates detailed test execution reports via 'pytest-html'.

## How to Run
1.Install dependencies: 'pip install -r requirements.txt'

2.Run tests with HTML report: 'pytest -v --html=report.html --self-contained-html'