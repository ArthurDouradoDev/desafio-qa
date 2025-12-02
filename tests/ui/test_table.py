import time
from pages import table_page
from utils.fake_info_generator import generate_registration_form_data

def test_web_table_lifecycle(driver):
    print("Iniciando navegador...")
    table_page.open_page(driver)

    print("Navegando até Web table...")
    table_page.access_web_table(driver)

    #1: Criar novo registro
    print("Criando novo registro...")
    table_page.click_add_record(driver)

    info = generate_registration_form_data()
    table_page.fill_registration_form(driver, info)
    table_page.submit_form(driver)

    # Validacao: Busca pelo email e vê se aparece na grid
    print(f"Buscando registro criado: {info['userEmail']}")
    table_page.search_record(driver, info['userEmail'])
    
    # Assert
    user_exists = table_page.check_record_presence(driver, info['userEmail'])
    assert user_exists is True, f"Erro: O email {info['userEmail']} nao foi encontrado na tabela após cadastro."

    #2 - Editar registro
    print("Editando registro (Adicionando sufixo ao sobrenome)...")
    table_page.edit_record(driver, "Edited")
    
    # Validacao: Verifica se o sobrenome mudou na grid
    new_last_name = info['lastName'] + "Edited"
    user_edited = table_page.check_record_presence(driver, new_last_name)
    
    assert user_edited is True, f"Erro: Sobrenome nao foi atualizado para {new_last_name}"
    print("Edicao validada com sucesso.")

    #3 - Deletar registro
    print("Deletando registro...")
    table_page.delete_record(driver)
    
    # Limpa a busca para resetar
    table_page.clear_search(driver)
    
    # Validacao Final: Tenta buscar de novo e garante que NAO encontra
    table_page.search_record(driver, info['userEmail'])
    user_deleted = table_page.check_record_presence(driver, info['userEmail'])
    
    assert user_deleted is False, "Erro: O registro deveria ter sido excluido, mas ainda está visivel."
    
    print("Criacao, edicao e exclusao finalizados com sucesso!")