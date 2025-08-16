# morango-py 🍓

API bancária de exemplo construída em Python (Flask) com autenticação e dados no Firebase (Auth + Firestore).

## Funcionalidades
- Cadastro e login de usuários (100% backend, sem front-end)
- Proteção de rotas com JWT do Firebase
- Consulta de saldo bancário

## Todo
- Estrutura para transferências, depósitos e saques
- **Futuramente** uma tela para facilitar autenticação nas requisições (session)

## Tecnologias
- Python 3.11+
- Flask
- Firebase Admin SDK
- Firestore

## Como rodar
1. Clone o repositório
2. Crie um ambiente virtual e instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Adicione o arquivo de credenciais do Firebase em `app/config/firebase-service-account.json`
4. Configure sua `apiKey` do Firebase no arquivo de rotas de autenticação
5. Rode a aplicação:
   ```bash
   python app/app.py
   ```

## Endpoints principais
- `POST /auth/register` - cadastro de usuário
- `POST /auth/login` - login e obtenção do JWT
- `GET /auth/me` - rota protegida, retorna dados do usuário autenticado
- `POST /auth/logout` - revoga tokens do usuário
- `GET /account/saldo` - consulta saldo do usuário autenticado

_Confira também a versão similar em **Go**, clicando [aqui](https://github.com/LucasLCabral/moranGo-pay)._