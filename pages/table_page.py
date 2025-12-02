import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def open_page(driver):
    driver.maximize_window()
    driver.get("https://demoqa.com/")

def remove_blocking_elements(driver):
    # Remove banners de propaganda e o footer que atrapalham cliques
    driver.execute_script("document.getElementById('fixedban').style.display = 'none';")
    driver.execute_script("document.querySelector('footer').style.display = 'none';")

    driver.execute_script("""
        var ads = document.querySelectorAll("iframe[id^='google_ads_iframe']");
        ads.forEach(function(ad) { ad.remove(); });
    """)

def access_web_table(driver):
    remove_blocking_elements(driver)
    actions = ActionChains(driver)
    wait = WebDriverWait(driver, 20)

    #1 -  Clicar em Elements
    card_elements = driver.find_element(By.XPATH, "//h5[text()='Elements']")
    actions.scroll_to_element(card_elements).scroll_by_amount(0, 200).perform()
    card_elements.click()

    #2 - Clicar em Web table
    menu_table = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Web Tables']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", menu_table)
    driver.execute_script("arguments[0].click();", menu_table)

def click_add_record(driver):
    remove_blocking_elements(driver)
    button_add = driver.find_element(By.ID, "addNewRecordButton")
    button_add.click()

def fill_registration_form(driver, information):
    remove_blocking_elements(driver)
    # Preenche o nome do usuario
    input_firstname = driver.find_element(By.ID, "firstName")
    input_firstname.send_keys(f"{information['firstName']}")

    # Preenche o sobrenome do usuario
    input_lastname = driver.find_element(By.ID, "lastName")
    input_lastname.send_keys(f"{information['lastName']}")
    
    # Preenche o email do usuario
    input_email = driver.find_element(By.ID, "userEmail")
    input_email.send_keys(f"{information['userEmail']}")

    # Preenche a idade do usuario
    input_age = driver.find_element(By.ID, "age")
    input_age.send_keys(f"{information['age']}")

    # Preenche o salario do usuario
    input_salary = driver.find_element(By.ID, "salary")
    input_salary.send_keys(f"{information['salary']}")

    # Preenche o departamento do usuario
    input_department = driver.find_element(By.ID, "department")
    input_department.send_keys(f"{information['department']}")

def submit_form(driver):
    remove_blocking_elements(driver)
    button_submit = driver.find_element(By.ID, "submit")
    button_submit.click()

def search_record(driver, keyword):
    remove_blocking_elements(driver)
    wait = WebDriverWait(driver, 10)
    # Digita no campo de busca para filtrar a tabela
    input_searchbox = wait.until(EC.element_to_be_clickable((By.ID, "searchBox")))
    
    input_searchbox.clear()
    input_searchbox.send_keys(keyword)
    time.sleep(1) # Espera visual para a tabela filtrar

def edit_record(driver, extra_text):
    remove_blocking_elements(driver)
    # Clica no lápis
    edit_icon = driver.find_element(By.CSS_SELECTOR, "span[title='Edit']")
    edit_icon.click()
    
    # Altera o sobrenome
    # Pequena espera para garantir que o modal abriu
    wait = WebDriverWait(driver, 10)
    input_lastname = wait.until(EC.visibility_of_element_located((By.ID, "lastName")))
    input_lastname.send_keys(extra_text)
    
    # Salva
    submit_form(driver)
    time.sleep(2) #Pausa Visual

def delete_record(driver):
    # Clica na lixeira do registro filtrado
    wait = WebDriverWait(driver, 10)
    delete_icon = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "span[title='Delete']")))
    delete_icon.click()

def clear_search(driver):
    input_searchbox = driver.find_element(By.ID, "searchBox")
    input_searchbox.clear()
    time.sleep(1)

def check_record_presence(driver, text_to_find):
    # Verifica se um texto existe na grid
    xpath = f"//div[@role='gridcell'][text()='{text_to_find}']"
    elements = driver.find_elements(By.XPATH, xpath)
    return len(elements) > 0