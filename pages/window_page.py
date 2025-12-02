import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Acesso básico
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

def access_windows_page(driver):
    remove_blocking_elements(driver)
    actions = ActionChains(driver)
    wait = WebDriverWait(driver, 10)

    #1 - Clicar no Card "Alerts, Frame & Windows"
    card_alerts = driver.find_element(By.XPATH, "//h5[text()='Alerts, Frame & Windows']")
    
    #2 - Scroll para evitar footer
    actions.scroll_to_element(card_alerts).scroll_by_amount(0, 200).perform()
    card_alerts.click()

    #3 - Clicar no menu lateral "Browser Windows"
    menu_browser_windows = wait.until(EC.presence_of_element_located((By.XPATH, "//span[text()='Browser Windows']")))
    
    #4 - Scroll para evitar o footer
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", menu_browser_windows)
    driver.execute_script("arguments[0].click();", menu_browser_windows)

def click_new_window_button(driver):
    # Apenas clica no botao 'New Window'
    wait = WebDriverWait(driver, 10)
    button_window = wait.until(EC.element_to_be_clickable((By.ID, "windowButton")))
    
    # Clique via JS para garantir que nao havera interceptacao
    driver.execute_script("arguments[0].click();", button_window)

def switch_to_new_window(driver):
    # Aguarda a nova window_element abrir e troca o foco para ela.
    main_window = driver.current_window_handle
    
    # Espera ate ter 2 window_elements
    wait = WebDriverWait(driver, 10)
    wait.until(EC.number_of_windows_to_be(2))

    # Encontra a nova window_element
    for window_element in driver.window_handles:
        if window_element != main_window:
            driver.switch_to.window(window_element)
            break
            
    return main_window

def get_new_window_text(driver):
    # Pega o texto de exemplo da nova window_element
    wait = WebDriverWait(driver, 10)
    text_element = wait.until(EC.visibility_of_element_located((By.ID, "sampleHeading")))
    return text_element.text

def close_window_and_return(driver, main_window):
    # Fecha a window_element atual (popup) e volta para a principal
    driver.close() # Fecha a aba atual
    time.sleep(2) #Pausa visual
    driver.switch_to.window(main_window) # Volta o foco