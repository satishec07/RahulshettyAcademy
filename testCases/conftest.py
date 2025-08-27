import os

import pytest
from utilities.readConfig import *
from selenium import webdriver
import smtplib
import ssl
from email.message import EmailMessage
driver = None


@pytest.fixture(scope='class')
def setup_teardown(request):
    global driver
    browser = readConfiguration('basic info', 'browser')
    if browser.__eq__('chrome'):
        driver = webdriver.Chrome()
    elif browser.__eq__('firefox'):
        driver = webdriver.Firefox()
    elif browser.__eq__('edge'):
        driver = webdriver.Edge()
    else:
        print("enter valid browser")
    url = readConfiguration('basic info', 'url')
    driver.get(url)
    driver.maximize_window()
    request.cls.driver = driver

    yield
    driver.close()


# ------------------------------
# HOOK: Capture screenshot on failure
# ------------------------------

@pytest.mark.hookwrapper  # this piece of code is required to generate html report
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            file_name = report.nodeid.replace("::", "_") + ".png"
            _capture_screenshot(file_name)
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))
        report.extra = extra


def _capture_screenshot(name):
    driver.get_screenshot_as_file(name)


########################################### email html report_______________
# def send_email_report(report_path, sender_email, sender_password, receiver_email):
#     """Send HTML report via email"""
#     msg = EmailMessage()
#     msg["Subject"] = "Pytest Automation Report"
#     msg["From"] = sender_email
#     msg["To"] = receiver_email
#     msg.set_content("Hi,\n\nPlease find attached the latest Pytest Automation Report.\n\nRegards,\nAutomation Team")
#
#     # Attach the report.html file
#     with open(report_path, "rb") as f:
#         file_data = f.read()
#         file_name = f.name
#     msg.add_attachment(file_data, maintype="text", subtype="html", filename=file_name)
#
#     # Send email via Gmail SMTP (change if Outlook/Yahoo/Office365)
#     context = ssl.create_default_context()
#     with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
#         server.login(sender_email, sender_password)
#         server.send_message(msg)
#         print("✅ Report sent successfully!")
#
#
# # -------------------------
# # Pytest Hook: After All Tests
# # -------------------------
# def pytest_sessionfinish(session, exitstatus):
#     report_file = "C:\\Users\\SATISH\\PycharmProjectOne\\HerokuappImple\\report.html"  # must match the pytest-html output filename
#     send_email_report(
#         report_path=report_file,
#         sender_email="satishec2017@gmail.com",
#         sender_password="Satish008#",  # use App Password if Gmail
#         receiver_email="satishec2017@gmail.com"
#     )
