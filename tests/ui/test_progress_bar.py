import time
from pages import progress_page

def test_progress_bar_logic(driver):
    print("Iniciando navegador")
    progress_page.open_page(driver)

    print("Navegando até Progress Bar")
    progress_page.access_progress_page(driver)

    # PARTE 1: Parar antes dos 25%
    print("Iniciando processo (Meta: Parar próximo aos 23%)...")
    # Passo o valor 18 como 'gatilho' para parar antes dos 25
    valor_parada = progress_page.run_process_until(driver, stop_limit=22)
    
    print(f"Parou em: {valor_parada}%")
    
    # Validações
    assert valor_parada <= 25, f"Erro: Passou de 25%. Parou em {valor_parada}%"
    assert valor_parada > 0, "Erro: A barra não iniciou."
    
    time.sleep(1) # Pausa visual

    # PARTE 2: Chegar a 100% e Resetar
    progress_page.finish_and_reset(driver)

    # Validação final (Barra deve estar zerada)
    valor_final = progress_page.get_progress_value(driver)
    assert valor_final == 0, f"Erro: O reset falhou. Valor atual: {valor_final}%"
    
    print("Teste finalizado com sucesso!")