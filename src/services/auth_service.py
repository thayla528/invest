
"""Serviços de autenticação e cadastro do Invest."""

import requests

from validation import LoginDraft, CadastroDraft, validar_login, validar_cadastro


base_url = 'http://192.168.0.25:5000'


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

    except requests.exceptions.RequestException:
        return {"msg": "Não foi possível conectar ao servidor."}


def cadastro(draft: CadastroDraft):
    url = f"{base_url}/usuarios"

    erros = validar_cadastro(draft)

    if erros:
        return {"erros": erros}

    dados = {
        "nome": draft.nome.strip(),
        "email": draft.email.strip().lower(),
        "cpf": draft.cpf,
        "senha": draft.senha,
        "telefone": draft.telefone
    }

    try:
        response = requests.post(
            url,
            json=dados,
            timeout=15
        )

        return response.json()

    except requests.exceptions.RequestException:
        return {"msg": "Não foi possível conectar ao servidor."}


def solicitar_recuperacao_senha(email: str):
    url = f"{base_url}/esqueci-senha"

    dados = {
        "email": email.strip().lower()
    }

    try:
        response = requests.post(
            url,
            json=dados,
            timeout=15
        )

        resultado = response.json()
        resultado["sucesso"] = response.ok

        return resultado

    except requests.exceptions.RequestException:
        return {
            "sucesso": False,
            "msg": "Não foi possível conectar ao servidor."
        }

    except ValueError:
        return {
            "sucesso": False,
            "msg": "O servidor retornou uma resposta inválida."
        }


def confirmar_recuperacao_senha(
    token: str,
    senha: str,
    confirmar_senha: str
):
    url = f"{base_url}/recuperar-senha"

    dados = {
        "token": token,
        "senha": senha,
        "confirmar_senha": confirmar_senha
    }

    try:
        response = requests.put(
            url,
            json=dados,
            timeout=15
        )

        resultado = response.json()
        resultado["sucesso"] = response.ok

        return resultado

    except requests.exceptions.RequestException:
        return {
            "sucesso": False,
            "msg": "Não foi possível conectar ao servidor."
        }

    except ValueError:
        return {
            "sucesso": False,
            "msg": "O servidor retornou uma resposta inválida."
        }
