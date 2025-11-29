from utils.user_generator import user_generator
from services.api_services import create_user, generate_token, authorized_user, get_books, rent_books, get_user_details

''' INSTRUÇÕES
O Desafio resume-se ao fluxo abaixo:
 • Criar um usuário (https://demoqa.com/Account/v1/User) OK
 • Gerar um token de acesso (https://demoqa.com/Account/v1/GenerateToken) OK
 • Confirmar se o usuário criado está autorizado (https://demoqa.com/Account/v1/Authorized) OK
 • Listar os livros disponíveis (https://demoqa.com/BookStore/v1/Books) OK
 • Alugar dois livros de livre escolha (https://demoqa.com/BookStore/v1/Books) OK
 • Listar os detalhes do usuário com os livros escolhidos (https://demoqa.com/Account/v1/User/{userID}) OK
'''
  
def test_full_challenge():
  #1 - Criar o usuario
  print("- Criando o usuario...")
  payload = user_generator()
  create_user_response = create_user(payload)
  status_create_user = create_user_response.status_code
  user_id = create_user_response.json()["userID"]
  assert status_create_user == 201, f"Falha! Esperava 201, mas retornou {status_create_user}"
  assert payload["userName"] == create_user_response.json()["username"]
  print(f"ID : {user_id}")
  print("")

  #2 - Gerar o token
  print("- Gerando o token...")
  token_response = generate_token(payload)
  status_generate_token = token_response.status_code
  token_data = token_response.json()
  token = token_data["token"]
  assert status_generate_token == 200, f"Falha! Esperava 200, mas retornou {status_create_user}"
  print(f"Token : {token}")
  print("")

  #3 - Autorizar o usuario
  print("- Autorizando o usuario...")
  authorized_user_response = authorized_user(payload)
  status_authorized_user = authorized_user_response.status_code
  authorized_user_data = authorized_user_response.json()
  assert status_authorized_user == 200, f"Falha! Esperava 200, mas retornou {status_authorized_user}"
  print(f"Usuario Autorizado? R:{authorized_user_data}")
  print("")

  #4 - Buscar e listar os livros
  print("- Buscando os livros...")
  get_books_response = get_books()
  status_get_books = get_books_response.status_code
  books = get_books_response.json()['books']
  assert status_get_books == 200, f"Falha! Esperava 200, mas retornou {status_get_books}"
  assert len(books) >= 2, "A API não retornou livros suficientes para alugar!"
  print("-------Livros Disponiveis:")
  for book in get_books_response.json()["books"]:
    print(f"Nome : {book['title']}")
    print(f"Autor : {book['author']}")
    print(f"ISBN : {book['isbn']}")
    print("-------")
  print("")

  #5 - Rent the books
  print("- Alugando os dois primeiros livros...")
  isbn_book_1 = books[0]['isbn']
  isbn_book_2 = books[1]['isbn']
  payload_books = {
    "userId": f"{user_id}",
    "collectionOfIsbns": [
      {
        "isbn": f"{isbn_book_1}"
      },
      {
        "isbn": f"{isbn_book_2}"
      }
    ]
  }
  rent_books_response = rent_books(payload_books, token)
  status_rent_books = rent_books_response.status_code
  assert status_rent_books == 201, f"Falha! Esperava 201, mas retornou {status_rent_books}. Mensagem de erro: {rent_books_response.text}"
  print("Livros alugados com sucesso!")
  print("")

  #6 - Listar os dados finais do usuario
  print("- Buscando informacoes do usuario...")
  get_user_response = get_user_details(user_id, token)
  status_get_user = get_user_response.status_code
  assert status_get_user == 200, f"Falha! Esperava 200, mas retornou {status_get_user}"
  get_user_data = get_user_response.json()
  print("-------Detalhes do Usuario:")
  print(f"ID : {get_user_data["userId"]}")
  print(f"Nome : {get_user_data["username"]}")
  print("-------Livros do Usuario:")
  for book in get_user_response.json()["books"]:
    print(f"Nome : {book["title"]}")
    print(f"Autor : {book["author"]}")
    print(f"ISBN : {book["isbn"]}")
    print("-------")
  pass