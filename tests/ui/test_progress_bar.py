import time
from pages import progress_page

def test_progress_bar_logic(driver):
    print("Iniciando navegador")
    progress_page.open_page(driver)

    print("Navegando até Progress Bar")
    progress_page.access_progress_page(driver)

    # 1 - Parar antes dos 25%
    print("Iniciando processo (Meta: Parar próximo aos 20%)...")
    # Passo o valor 20 como 'gatilho' para parar antes dos 25
    stop_value = progress_page.run_process_until(driver, stop_limit=20)
    
    print(f"Parou em: {stop_value}%")
    
    # Validacões
    assert stop_value <= 25, f"Erro: Passou de 25%. Parou em {stop_value}%"
    assert stop_value > 0, "Erro: A barra nao iniciou."
    
    time.sleep(1) # Pausa visual

    # PARTE 2: Chegar a 100% e Resetar
    progress_page.finish_and_reset(driver)

    # Validacao final (Barra deve estar zerada)
    final_value = progress_page.get_progress_value(driver)
    assert final_value == 0, f"Erro: O reset falhou. Valor atual: {final_value}%"
    
    print("Teste finalizado com sucesso!")