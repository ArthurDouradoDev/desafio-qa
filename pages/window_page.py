import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Acesso básico
def open_page(driver):
    driver.maximize_window()
    driver.get("https://demoqa.com/")

def access_windows_page(driver):
    """
    Navega: Home -> Alerts, Frame & Windows -> Browser Windows
    """
    actions = ActionChains(driver)
    wait = WebDriverWait(driver, 10)

    # 1. Clicar no Card "Alerts, Frame & Windows"
    # Usando XPath pelo texto, como você fez
    card_alerts = driver.find_element(By.XPATH, "//h5[text()='Alerts, Frame & Windows']")
    
    # Scroll para evitar footer
    actions.scroll_to_element(card_alerts).scroll_by_amount(0, 200).perform()
    card_alerts.click()

    # 2. Clicar no menu lateral "Browser Windows"
    menu_browser_windows = wait.until(EC.presence_of_element_located((By.XPATH, "//span[text()='Browser Windows']")))
    
    # Scroll defensivo (block: center coloca o elemento no meio da tela)
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", menu_browser_windows)
    driver.execute_script("arguments[0].click();", menu_browser_windows)

def click_new_window_button(driver):
    """
    Apenas clica no botão 'New Window'
    """
    wait = WebDriverWait(driver, 10)
    button_window = wait.until(EC.element_to_be_clickable((By.ID, "windowButton")))
    
    # Clique via JS para garantir que não haverá interceptação
    driver.execute_script("arguments[0].click();", button_window)

def switch_to_new_window(driver):
    """
    Aguarda a nova janela abrir e troca o foco para ela.
    RETORNA: O ID da janela principal (para podermos voltar depois)
    """
    janela_principal = driver.current_window_handle
    
    # Espera até ter 2 janelas
    wait = WebDriverWait(driver, 10)
    wait.until(EC.number_of_windows_to_be(2))

    # Sua lógica de loop para encontrar a nova janela
    for janela in driver.window_handles:
        if janela != janela_principal:
            driver.switch_to.window(janela)
            break
            
    return janela_principal

def get_new_window_text(driver):
    """
    Pega o texto de exemplo da nova janela
    """
    wait = WebDriverWait(driver, 10)
    elemento_texto = wait.until(EC.visibility_of_element_located((By.ID, "sampleHeading")))
    return elemento_texto.text

def close_window_and_return(driver, janela_principal):
    """
    Fecha a janela atual (popup) e volta para a principal
    """
    driver.close() # Fecha a aba atual
    driver.switch_to.window(janela_principal) # Volta o foco