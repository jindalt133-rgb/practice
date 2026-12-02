from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://the-internet.herokuapp.com/tables")

    wait = WebDriverWait(driver, 10)

    # row = wait.until(
    #     EC.presence_of_element_located(
    #         (By.XPATH, "//td[normalize-space()='Smith']/parent::tr")
    #     )
    # )
    # cells = row.find_elements(By.TAG_NAME, "td")

    # row_data = []

    # for cell in cells:
    #     row_data.append(cell.text)

    # print(row_data)


    # first_name = wait.until(
    #     EC.presence_of_element_located(
    #         (By.XPATH, "//td[normalize-space()='Smith']/following-sibling::td[1]")
    #     )
    # )

    # print(first_name.text)

    
    # smith_cells = wait.until(
    #     EC.presence_of_all_elements_located(
    #         (By.XPATH, "//td[normalize-space()='Smith']")
    #     )
    # )

    # print("Total Smith cells:", len(smith_cells))

    
    # for cell in smith_cells:
    #     table = cell.find_element(By.XPATH, "./ancestor::table")
    #     print("Table ID:", table.get_attribute("id"))

    # smith_table1 = driver.find_elements(
    #     By.XPATH,
    #     "//td[normalize-space()='Smith'][ancestor::table[@id='table1']]"
    # )

    # print("Smith cells in table1:", len(smith_table1))

    # assert len(smith_table1) == 1, "Expected exactly one Smith cell in table1"



    
    # due_price = wait.until(
    #     EC.presence_of_element_located(
    #         (
    #             By.XPATH,
    #             "//table[@id='table1']//td[normalize-space()='jdoe@hotmail.com']/following-sibling::td[starts-with(normalize-space(),'$')]"
    #         )
    #     )
    # )// this is correct
    
    # due_price= wait.until(EC.presence_of_element_located(
    #           (By.XPATH, "//td[starts-with(normalize-space(),'$')][ancestor::table[@id='table1']][../td[normalize-space()='jdoe@hotmail.com']]")))// this is the another way to do same task

    # print(due_price.text)

    # assert due_price.text == "$100.00", \
    #     f"Actual price: {due_price.text}"
    # matches = driver.find_elements(By.XPATH, "//table[@id='table1']//td[normalize-space()='jdoe@hotmail.com']/following-sibling::td[starts-with(normalize-space(),'$')]")
    # assert len(matches) == 1, f"Expected 1 match, got {len(matches)}"



    wait = WebDriverWait(driver, 10)


    # first_name = wait.until(
    #     EC.presence_of_element_located(
    #         (By.XPATH, "//table[@id='table1']//td[normalize-space()='fbach@yahoo.com']/preceding-sibling::td[1]")
    #     )
    # )
    # print("Preceding sibling [1]:", first_name.text)

    
    # last_name_cells = driver.find_elements(
    #     By.XPATH,
    #     "//table[@id='table1']//td[normalize-space()='fbach@yahoo.com']/preceding-sibling::td[2]"
    # )

    # assert len(last_name_cells) == 1, f"Expected 1 cell, found {len(last_name_cells)}"

    # last_name = last_name_cells[0]

    # print("Preceding sibling [2]:", last_name.text)

    # assert last_name.text == "Bach", f"Expected Bach, got {last_name.text}"
    
finally:
    driver.quit()