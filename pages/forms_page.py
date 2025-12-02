import random
import os

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Configuração do Webdriver + Acesso ao site
def open_page(driver):
    driver.maximize_window()
    driver.get("https://demoqa.com/")

# Encontrar o elemento de "Forms" e acessar
def access_forms_page(driver):
    actions = ActionChains(driver)
    button_forms = driver.find_element(By.XPATH, "//h5[text()='Forms']")
    #Ação de scroll para permitir o clique (por conta do footer)
    actions.scroll_to_element(button_forms).scroll_by_amount(0, 200).perform()
    button_forms.click()
    #Encontra o botão practice form
    button_practice = driver.find_element(By.XPATH, "//span[text()='Practice Form']")
    button_practice.click()

def fill_form(driver, information):
    input_firstname = driver.find_element(By.ID, "firstName")
    input_firstname.send_keys(f"{information["firstName"]}")

    input_lastname = driver.find_element(By.ID, "lastName")
    input_lastname.send_keys(f"{information["lastName"]}")
    
    input_email = driver.find_element(By.ID, "userEmail")
    input_email.send_keys(f"{information["userEmail"]}")

    input_mobile = driver.find_element(By.ID, "userNumber")
    input_mobile.send_keys(f"{information["userNumber"]}")

    input_birthdate = driver.find_element(By.ID, "dateOfBirthInput")
    input_birthdate.send_keys(Keys.CONTROL, 'a')
    input_birthdate.send_keys(f"{information["dateOfBirth"]}")
    input_birthdate.send_keys(Keys.ENTER)
    
    input_address = driver.find_element(By.ID, "currentAddress")
    input_address.send_keys(f"{information["currentAddress"]}")
    
    current_directory = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.abspath(os.path.join(current_directory, '..', 'resources', 'arquivo.txt'))
    input_uploadPicture = driver.find_element(By.ID, "uploadPicture")
    input_uploadPicture.send_keys(file_path)

    dropdown_state = driver.find_element(By.ID, "react-select-3-input")
    dropdown_city = driver.find_element(By.ID, "react-select-4-input")
    i = 0
    k = 0
    opcao_state = random.randint(0,3)
    opcao_city = random.randint(0,3)
    while i < opcao_state:
        dropdown_state.send_keys(Keys.ARROW_DOWN)
        i+= 1
    dropdown_state.send_keys(Keys.ENTER)

    while k < opcao_city:
        dropdown_city.send_keys(Keys.ARROW_DOWN)
        k += 1
    dropdown_city.send_keys(Keys.ENTER)

    input_subjects = driver.find_element(By.ID, "subjectsInput")
    subjects = ["Maths", "Chemistry", "Computer Science", "Commerce", "Economics", "English", "Arts", "History"]
    subjects_sorteadas = random.sample(subjects, k=3)
    # Loop para inserir cada materia selecionada
    for subject in subjects_sorteadas:
        input_subjects.send_keys(subject)
        input_subjects.send_keys(Keys.TAB)

    options_gender = driver.find_elements(By.CLASS_NAME, "custom-radio")
    random.choice(options_gender).click()

    options_hobbies = driver.find_elements(By.CLASS_NAME, "custom-checkbox")
    hobbies_sorteados = random.sample(options_hobbies, k=random.randint(1, 3))
    for hobby in hobbies_sorteados:
        hobby.click()

def submit_form(driver):
    button_submit = driver.find_element(By.ID, "submit")
    button_submit.click()

def validate_popup(driver, texto_esperado):
    # 1. Configura a espera
    wait = WebDriverWait(driver, 30)
    # 2. Aguarda até que o modal esteja VISÍVEL na tela
    modal_titulo = wait.until(EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg")))
    return modal_titulo.text

def close_popup(driver):
    button_close_popup = driver.find_element(By.ID, "closeLargeModal")
    button_close_popup.click()