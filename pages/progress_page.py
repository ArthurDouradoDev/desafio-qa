import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Acesso basico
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

# Navegacao até o Widget
def access_progress_page(driver):
    remove_blocking_elements(driver)
    actions = ActionChains(driver)
    #1 - Widgets
    button_widgets = driver.find_element(By.XPATH, "//h5[text()='Widgets']")
    actions.scroll_to_element(button_widgets).scroll_by_amount(0, 200).perform()
    button_widgets.click()

    #2 - Progress Bar
    wait = WebDriverWait(driver, 10)
    button_menu_progress = wait.until(EC.presence_of_element_located((By.XPATH, "//span[text()='Progress Bar']")))
    
    # Scroll forcado via JS para o centro da tela (footer estava gerando problemas)
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button_menu_progress)
    # Clique forcado via JS (ignora o footer se ele ainda estiver lá)
    driver.execute_script("arguments[0].click();", button_menu_progress)

def run_process_until(driver, stop_limit):
    remove_blocking_elements(driver)
    # Inicia a barra e para quando atingir o limite definido.
    # Retorna o valor em que parou.
    button_start_stop = driver.find_element(By.ID, "startStopButton")
    barra_progresso = driver.find_element(By.CSS_SELECTOR, ".progress-bar")

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", barra_progresso)

    # Inicia
    button_start_stop.click()

    valor_final = 0
    
    while True:
        valor_texto = barra_progresso.get_attribute("aria-valuenow")
        valor_atual = int(valor_texto) if valor_texto else 0
        
        # Lógica de Parada (Usando o parametro stop_limit)
        if valor_atual >= stop_limit:  
            button_start_stop.click()
            valor_final = valor_atual
            break
            
    return valor_final

def finish_and_reset(driver):
    remove_blocking_elements(driver)
    # Continua o processo até 100% e reseta.
    button_start_stop = driver.find_element(By.ID, "startStopButton")
    
    # Clica novamente para continuar de onde parou
    button_start_stop.click()

    # Espera o botao reset aparecer (sinal de 100%)
    wait = WebDriverWait(driver, 30)
    button_reset = wait.until(EC.visibility_of_element_located((By.ID, "resetButton")))

    print("Chegou em 100%! Resetando...")
    time.sleep(1) #Pausa Visual
    button_reset.click()
    time.sleep(2) #Pausa Visual

def get_progress_value(driver):
    remove_blocking_elements(driver)
    # Funcao auxiliar para validar o valor atual da barra
    barra_progresso = driver.find_element(By.CSS_SELECTOR, ".progress-bar")
    valor_texto = barra_progresso.get_attribute("aria-valuenow")
    return int(valor_texto) if valor_texto else 0