from pages import forms_page
from utils.fake_info_generator_ui import generate_forms_data

def test_form(driver):
    print("Iniciando navegador")
    forms_page.open_page(driver)

    print("Acessando a pagina do formulario")
    forms_page.access_forms_page(driver)
    
    print("Gerando as informacoes para o preenchimento")
    data = generate_forms_data()
    
    print("Preenchendo o formulario")
    forms_page.fill_form(driver, data)

    print("Enviando o formulário...")
    forms_page.submit_form(driver)

    expected_response = "Thanks for submitting the form"
    response = forms_page.validate_popup(driver, expected_response)
    assert response == expected_response, f"Erro: Esperava '{expected_response}', mas retornou '{response}'"
    forms_page.close_popup(driver)

    