import requests

BASE_URL = "https://demoqa.com/"

def create_user(payload):
  return requests.post(BASE_URL + "Account/v1/User", json=payload)

def generate_token(payload):
  return requests.post(BASE_URL + "Account/v1/GenerateToken", json=payload)

def authorized_user(payload):
  return requests.post(BASE_URL + "Account/v1/Authorized", json=payload)

def get_user_details(user_id, token):
  headers = {
        "Authorization": f"Bearer {token}",
    }
  return requests.get(BASE_URL + f"Account/v1/User/{user_id}", headers=headers)

def get_books():
  return requests.get(BASE_URL + "BookStore/v1/Books")

def rent_books(payload, token):
    headers = {
        "Authorization": f"Bearer {token}",
    }
    return requests.post(BASE_URL + "BookStore/v1/Books", json=payload, headers=headers)