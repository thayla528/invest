import requests

from validation import LoginDraft, validar_login

base_url = 'http://192.168.0.25:5000'


def cadastro(nome, email, cpf, senha, telefone):
    url = f"{base_url}/usuarios"

    dados = {
        "nome": nome,
        "email": email,
        "cpf": cpf,
        "senha": senha,
        "telefone": telefone
    }

    try:
        response = requests.post(url, json=dados, timeout=15)

        if response.status_code == 201:
            return response.json()

        return response.json()

    except requests.exceptions.RequestException as erro:
        return {"msg": f"Erro ao conectar com a API: {erro}"}


def get_login(draft: LoginDraft):
    url = f"{base_url}/login"

    erros = validar_login(draft)

    if erros:
        return {"erros": erros}

    dados = {
        "email": draft.email.strip().lower(),
        "senha": draft.password
    }

    try:
        response = requests.post(
            url,
            json=dados,
            timeout=15
        )

        return response.json()

    except requests.exceptions.RequestException as erro:
        return {"msg": f"Erro de conexão: {erro}"}
