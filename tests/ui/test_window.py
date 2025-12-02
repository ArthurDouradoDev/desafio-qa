import time
from pages import window_page

def test_new_window_interaction(driver):
    print("Iniciando navegador...")
    window_page.open_page(driver)

    print("Navegando até Browser Windows...")
    window_page.access_windows_page(driver)

    print("Clicando em 'New Window'...")
    window_page.click_new_window_button(driver)

    print("Trocando o foco para a nova janela...")
    # Essa função retorna o ID da janela original para usarmos depois
    janela_original = window_page.switch_to_new_window(driver)

    # --- AGORA O SELENIUM ESTÁ NA NOVA JANELA ---
    
    print("Validando o texto...")
    texto_capturado = window_page.get_new_window_text(driver)
    
    expected_text = "This is a sample page"
    assert texto_capturado == expected_text, f"Erro: Esperava '{expected_text}', mas veio '{texto_capturado}'"
    print(f"Sucesso! Texto encontrado: {texto_capturado}")

    time.sleep(1) # Pausa visual opcional

    print("Fechando janela e retornando ao foco principal...")
    window_page.close_window_and_return(driver, janela_original)
    
    print("Teste finalizado.")