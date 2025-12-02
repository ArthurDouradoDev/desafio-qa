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

def access_sortable_page(driver):
    remove_blocking_elements(driver)
    actions = ActionChains(driver)
    wait = WebDriverWait(driver, 10)

    #1 - Clicar em Interactions
    card_interactions = driver.find_element(By.XPATH, "//h5[text()='Interactions']")
    actions.scroll_to_element(card_interactions).scroll_by_amount(0, 200).perform()
    card_interactions.click()

    #2 - Clicar em Sortable
    menu_sortable = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Sortable']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", menu_sortable)
    driver.execute_script("arguments[0].click();", menu_sortable)

def get_current_order(driver):
    remove_blocking_elements(driver)
    # Retorna uma lista com a ordem atual dos itens na tela
    elements = driver.find_elements(By.CSS_SELECTOR, ".vertical-list-container .list-group-item")
    return [element.text for element in elements]

def sort_by_list(driver, target_order):
    remove_blocking_elements(driver)
    actions = ActionChains(driver)
    
    # Antes de comecar, defini para mover a lista inteira para o meio da tela, para evitar problemas com o footer
    container = driver.find_element(By.CSS_SELECTOR, ".vertical-list-container")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", container)
    time.sleep(0.5) # Pequena pausa para o scroll terminar

    # Itera sobre a ordem desejada. Ex: index 0 tem que ser "One"
    for index, item_text in enumerate(target_order):
        #1 - Encontra onde o elemento desejado está AGORA
        # Usa o XPath para pegar pelo texto específico
        source_element = driver.find_element(By.XPATH, f"//div[contains(@class, 'vertical-list-container')]//div[text()='{item_text}']")
        
        #2 - Encontra qual elemento está ocupando a posicao alvo
        current_list_elements = driver.find_elements(By.CSS_SELECTOR, ".vertical-list-container .list-group-item")
        target_element = current_list_elements[index]

        #3 - Se o elemento já nao estiver no lugar certo, sera movido
        if source_element != target_element:
            # Drag and Drop manual
            (actions
             .click_and_hold(source_element)
             .move_to_element(target_element)
             .release()
             .perform())
            
            # Pausa curta
            time.sleep(0.5)