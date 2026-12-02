import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver(tmp_path):
    options = webdriver.ChromeOptions()

    options.add_experimental_option("prefs", {
        "download.default_directory": str(tmp_path),
        "download.prompt_for_download": False,
        "plugins.always_open_pdf_externally": True
    })

    browser = webdriver.Chrome(options=options)
    browser.maximize_window()

    yield browser, tmp_path

    browser.quit()


def test_multi_level_hover(driver):
    browser, download_dir = driver

    # 1. Open website
    browser.get("https://the-internet.herokuapp.com/jqueryui/menu")

    wait = WebDriverWait(browser, 10)

    # 2. Verify heading
    heading = browser.find_element(By.TAG_NAME, "h3").text

    assert heading == "JQueryUI - Menu", \
        f"Unexpected heading: {heading}"

    # 3. Hover over Enabled
    enabled = wait.until(
        EC.visibility_of_element_located((By.LINK_TEXT, "Enabled"))
    )

    ActionChains(browser).move_to_element(enabled).perform()

    # 4. Wait for Downloads and hover
    downloads = wait.until(
        EC.visibility_of_element_located((By.LINK_TEXT, "Downloads"))
    )

    ActionChains(browser).move_to_element(downloads).perform()

    # 5. Wait until PDF is clickable
    pdf = wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "PDF"))
    )

    # 6. Verify PDF hyperlink
    href = pdf.get_attribute("href")

    assert href is not None and href.endswith(
        "/download/jqueryui/menu/menu.pdf"
    ), f"Unexpected PDF link: {href}"

    # 7. Click PDF to download
    ActionChains(browser).move_to_element(pdf).click().perform()

    # 8. Define expected downloaded file
    downloaded_file = download_dir / "menu.pdf"

    # 9. Wait until download completes
    WebDriverWait(browser, 20).until(
        lambda d: (
            downloaded_file.is_file()
            and downloaded_file.stat().st_size > 0
            and not list(download_dir.glob("*.crdownload"))
        ),
        message="PDF download did not complete within 20 seconds"
    )

    # 10. Verify downloaded file
    assert downloaded_file.is_file(), "PDF file was not downloaded"

    assert downloaded_file.stat().st_size > 0, \
        "Downloaded PDF is empty"

    # 11. Verify PDF header
    with downloaded_file.open("rb") as f:
        assert f.read(5) == b"%PDF-", \
            "Downloaded file does not have a valid PDF header"

    print(f"\nPDF downloaded successfully: {downloaded_file}")

    # 12. Configure another Chrome browser for PDF viewing
    pdf_options = webdriver.ChromeOptions()

    pdf_options.add_experimental_option("prefs", {
        "plugins.always_open_pdf_externally": False
    })

    # 13. Launch separate Chrome browser
    pdf_browser = webdriver.Chrome(options=pdf_options)

    try:
        # 14. Convert local PDF path to file URL
        pdf_url = downloaded_file.resolve().as_uri()

        # 15. Open downloaded PDF
        pdf_browser.get(pdf_url)

        # 16. Verify browser navigated to PDF URL
        assert pdf_browser.current_url == pdf_url, \
            f"Unexpected PDF URL: {pdf_browser.current_url}"

        print("Downloaded PDF opened in Chrome")

    finally:
        # 17. Close PDF browser
        pdf_browser.quit()