from faker import Faker
import random

fake = Faker()

def generate_api_user():
    user_info = {
        "userName": f"test_user_{fake.user_name()}_{fake.random_int(min=1, max=1000)}",
        "password": f"Test@{fake.random_int(min=1000, max=9999)}!"
    }
    return user_info

def generate_user():
    dados_usuario = {
        "nome": fake.first_name(),
        "sobrenome": fake.last_name(),
        "email": fake.email(),
        "celular": fake.numerify(text='##########'), # Garante 10 digitos
        "endereco": fake.address().replace("\n", ", ") # Remove quebra de linha
    }
    return dados_usuario

def generate_registration_form_data():
    registration_forms_data = {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "userEmail": fake.email(),
        "age": random.randint(18, 60),
        "salary": random.randint(4000, 50000),
        "department": random.choice(["IT", "HR", "Sales", "Marketing"])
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