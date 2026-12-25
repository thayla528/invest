
"""Rascunhos e validações locais dos formulários públicos."""

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class LoginDraft:
    email: str = ""
    password: str = ""


@dataclass(frozen=True)
class CadastroDraft:
    nome: str = ""
    email: str = ""
    cpf: str = ""
    senha: str = ""
    confirmar_senha: str = ""
    telefone: str = ""


def validar_email(email: str) -> bool:
    email = email.strip()

    if len(email) > 100:
        return False

    return bool(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email))


def validar_login(draft: LoginDraft) -> dict[str, str]:
    erros: dict[str, str] = {}

    if not validar_email(draft.email):
        erros["email"] = "Informe um e-mail válido com até 100 caracteres."

    if not draft.password:
        erros["password"] = "Informe sua senha."

    return erros


def validar_cpf(valor: str) -> bool:
    digitos = re.sub(r"\D", "", valor)

    if len(digitos) != 11 or len(set(digitos)) == 1:
        return False

    for tamanho in (9, 10):
        soma = sum(
            int(digitos[i]) * (tamanho + 1 - i)
            for i in range(tamanho)
        )

        resto = (soma * 10) % 11
        digito = 0 if resto == 10 else resto

        if digito != int(digitos[tamanho]):
            return False

    return True


def validar_cadastro(draft: CadastroDraft) -> dict[str, str]:
    erros: dict[str, str] = {}

    nome = draft.nome.strip()
    email = draft.email.strip()
    telefone = re.sub(r"\D", "", draft.telefone)

    if len(nome.split()) < 2:
        erros["nome"] = "Informe seu nome e sobrenome."
    elif len(nome) > 100:
        erros["nome"] = "O nome deve ter no máximo 100 caracteres."

    if not validar_cpf(draft.cpf):
        erros["cpf"] = "Informe um CPF válido."

    if not validar_email(email):
        erros["email"] = "Informe um e-mail válido com até 100 caracteres."

    if len(telefone) not in (10, 11):
        erros["telefone"] = "Informe um telefone válido com DDD."

    if len(draft.senha) < 8:
        erros["senha"] = "Use uma senha com pelo menos 8 caracteres."

    if draft.confirmar_senha != draft.senha:
        erros["confirmar_senha"] = "As senhas não conferem."

    return erros
