import random
import os
import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configuracao do Webdriver + Acesso ao site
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

# Encontrar o elemento de "Forms" e acessar
def access_forms_page(driver):
    remove_blocking_elements(driver)
    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)
    
    # Espera o elemento aparecer antes de buscar
    button_forms = wait.until(EC.visibility_of_element_located((By.XPATH, "//h5[text()='Forms']")))
    
    #Acao de scroll para permitir o clique (por conta do footer)
    actions.scroll_to_element(button_forms).scroll_by_amount(0, 200).perform()
    button_forms.click()
    
    #Encontra o botao practice form
    button_practice = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Practice Form']")))
    button_practice.click()

def fill_form(driver, information):
    remove_blocking_elements(driver)
    wait = WebDriverWait(driver, 10) # Definindo o wait geral da funcao
    # Preenche o nome do usuario
    input_firstname = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
    input_firstname.send_keys(f"{information['firstName']}")

    # Preenche o sobrenome do usuario
    input_lastname = wait.until(EC.visibility_of_element_located((By.ID, "lastName")))
    input_lastname.send_keys(f"{information['lastName']}")
    
    # Preenche o email do usuario
    input_email = wait.until(EC.visibility_of_element_located((By.ID, "userEmail")))
    input_email.send_keys(f"{information['userEmail']}")

    # Preenche o telefone do usuario
    input_mobile = wait.until(EC.visibility_of_element_located((By.ID, "userNumber")))
    input_mobile.send_keys(f"{information['userNumber']}")

    # Preenche a data de nascimento do usuario
    input_birthdate = wait.until(EC.visibility_of_element_located((By.ID, "dateOfBirthInput")))
    input_birthdate.click() # Clica para garantir foco antes do CTRL+A
    input_birthdate.send_keys(Keys.CONTROL, 'a')
    input_birthdate.send_keys(f"{information['dateOfBirth']}")
    input_birthdate.send_keys(Keys.ENTER)
    
    # Preenche o endereco do usuario
    input_address = wait.until(EC.visibility_of_element_located((By.ID, "currentAddress")))
    input_address.send_keys(f"{information['currentAddress']}")
    
    # Envia o arquivo.txt
    current_directory = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.abspath(os.path.join(current_directory, '..', 'resources', 'arquivo.txt')) 
    # Usa presence_of_element pois input file costuma ser hidden (invisivel)
    input_uploadPicture = wait.until(EC.presence_of_element_located((By.ID, "uploadPicture")))
    input_uploadPicture.send_keys(file_path)

    # Preenche o campo "subjects" com materias selecionadas aleatoriamente
    input_subjects = driver.find_element(By.ID, "subjectsInput")
    subjects = ["Maths", "Chemistry", "Computer Science", "Commerce", "Economics", "English", "Arts", "History"]
    subjects_sorteadas = random.sample(subjects, k=3)
    # Loop para inserir cada materia selecionada
    for subject in subjects_sorteadas:
        input_subjects.send_keys(subject)
        wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "subjects-auto-complete__menu")))
        input_subjects.send_keys(Keys.TAB)

    # Escolhe uma opcao aleatoria para genero
    options_gender = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "custom-radio")))
    random.choice(options_gender).click()

    # Escolhe uma quantidade aleatoria de opcoes para hobbies e as seleciona
    options_hobbies = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "custom-checkbox")))
    hobbies_sorteados = random.sample(options_hobbies, k=random.randint(1, 3))
    for hobby in hobbies_sorteados:
        hobby.click()

    # 1. Rola ate o elemento para evitar erros de visibilidade
    dropdown_state = wait.until(EC.element_to_be_clickable((By.ID, "state")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown_state)
    dropdown_state.click()

    # Espera as opcoes aparecerem no DOM e clica em uma aleatoria
    options_state = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "[id^='react-select-3-option']")))
    random.choice(options_state).click()

    # Repete a logica segura para cidade
    dropdown_city = wait.until(EC.element_to_be_clickable((By.ID, "city")))
    dropdown_city.click()
    
    options_city = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "[id^='react-select-4-option']")))
    random.choice(options_city).click()

def submit_form(driver):
    remove_blocking_elements(driver)
    button_submit = driver.find_element(By.ID, "submit")
    button_submit.click()
    time.sleep(2) #Pausa visual

def validate_popup(driver):
    remove_blocking_elements(driver)
    # 1. Configura a espera
    wait = WebDriverWait(driver, 30)
    # 2. Aguarda até que o modal esteja VISÍVEL na tela
    modal_titulo = wait.until(EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg")))
    return modal_titulo.text

def close_popup(driver):
    # 1. Tenta limpar a tela
    remove_blocking_elements(driver)

    wait = WebDriverWait(driver, 10)
    
    # 2. Espera o botão existir no DOM (não precisa estar visível/clicável para o JS funcionar, mas é bom garantir presença)
    button_close_popup = wait.until(EC.presence_of_element_located((By.ID, "closeLargeModal")))
    
    # 3. Garante que ele está na tela (opcional para JS, mas ajuda em debugging visual)
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button_close_popup)
    
    # 4. A SOLUÇÃO "NUCLEAR": Clique via JavaScript
    # Isso ignora se tem banner, se tem footer ou se o elemento está escondido.
    driver.execute_script("arguments[0].click();", button_close_popup)