import time
from pages import table_page
from utils.fake_info_generator_ui import generate_registration_form_data

def test_web_table_lifecycle(driver):
    print("Iniciando navegador...")
    table_page.open_page(driver)

    print("Navegando até Web table...")
    table_page.access_web_table(driver)

    # --- 1: Criar novo registro ---
    print("Criando novo registro...")
    table_page.click_add_record(driver)

    info = generate_registration_form_data()
    table_page.fill_registration_form(driver, info)
    table_page.submit_form(driver)

    # Validação: Busca pelo email e vê se aparece na grid
    print(f"Buscando registro criado: {info['userEmail']}")
    table_page.search_record(driver, info['userEmail'])
    
    # Assert
    encontrou = table_page.check_record_presence(driver, info['userEmail'])
    assert encontrou is True, f"Erro: O email {info['userEmail']} não foi encontrado na tabela após cadastro."

    # --- 2: Editar registro ---
    print("Editando registro (Adicionando sufixo ao sobrenome)...")
    # Como já buscamos pelo email, o registro único está na tela. Basta clicar no edit.
    table_page.edit_record(driver, "Edited")
    
    # Validação: Verifica se o sobrenome mudou na grid
    novo_sobrenome = info['lastName'] + "Edited"
    encontrou_editado = table_page.check_record_presence(driver, novo_sobrenome)
    
    assert encontrou_editado is True, f"Erro: Sobrenome não foi atualizado para {novo_sobrenome}"
    print("Edição validada com sucesso.")

    # --- 3: Deletar registro ---
    print("Deletando registro...")
    table_page.delete_record(driver)
    
    # Limpa a busca para resetar
    table_page.clear_search(driver)
    
    # Validação Final: Tenta buscar de novo e garante que NÃO encontra
    table_page.search_record(driver, info['userEmail'])
    encontrou_deletado = table_page.check_record_presence(driver, info['userEmail'])
    
    assert encontrou_deletado is False, "Erro: O registro deveria ter sido excluído, mas ainda está visível."
    
    print("Ciclo Criar -> Editar -> Deletar finalizado com sucesso!")