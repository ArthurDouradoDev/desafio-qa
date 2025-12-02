from faker import Faker

fake = Faker()

def generate_user():
    dados_usuario = {
        "nome": fake.first_name(),
        "sobrenome": fake.last_name(),
        "email": fake.email(),
        "celular": fake.numerify(text='##########'), # Garante 10 dígitos
        "endereco": fake.address().replace("\n", ", ") # Remove quebra de linha
    }

    return dados_usuario

def generate_registration_form_data():
    registration_forms_data = {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "userEmail": fake.email(),
        "age": fake.numerify(text='##'), # Garante 10 dígitos
        "salary": fake.numerify(text='######'),
        "department": fake.text(max_nb_chars=20)
    }

    return registration_forms_data

def generate_forms_data():
    forms_data = {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "userEmail": fake.email(),
        "userNumber": fake.numerify(text='##########'),
        "dateOfBirth": fake.date_object().strftime("%m/%d/%Y"),
        "currentAddress": fake.address()
    }
    return forms_data