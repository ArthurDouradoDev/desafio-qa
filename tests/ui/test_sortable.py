import time
from pages import sortable_page

def test_sortable_logic(driver):
    # Definicao das ordens esperadas
    ascending_order = ["One", "Two", "Three", "Four", "Five", "Six"]
    descending_order = ["Six", "Five", "Four", "Three", "Two", "One"]

    print("Iniciando teste de Sortable...")
    sortable_page.open_page(driver)

    print("Acessando pagina do Sortable...")
    sortable_page.access_sortable_page(driver)

    print("Analisando ordem inicial...")
    current_order = sortable_page.get_current_order(driver)
    print(f"Ordem atual: {current_order}")

    #Logica de Decisao
    if current_order == ascending_order:
        print("A lista ja veio ordenada! Iniciando inversao da ordem (deixar decrescente)...")
        
        #1 - Deixa Decrescente
        sortable_page.sort_by_list(driver, descending_order)
        
        # Valida se inverteu mesmo
        temp_order = sortable_page.get_current_order(driver)
        assert temp_order == descending_order, "Erro: Falha ao tentar inverter a lista."
        print("Lista invertida com sucesso. Agora vamos ordenar corretamente.")
        time.sleep(1)

    #2 - Ordena (Deixa Crescente)
    print("Ordenando para Crescente...")
    sortable_page.sort_by_list(driver, ascending_order)

    # Validacao Final
    final_order = sortable_page.get_current_order(driver)
    print(f"Ordem Final: {final_order}")

    assert final_order == ascending_order, f"Falha: Esperava {ascending_order}, mas obteve {final_order}"
    
    print("Sucesso! Elementos ordenados corretamente.")