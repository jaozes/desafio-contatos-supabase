# -*- coding: utf-8 -*-
"""Script para enviar mensagens no WhatsApp via Z-API usando contatos do Supabase.

Fluxo geral:
1) Carrega variáveis de ambiente (.env) com credenciais das APIs.
2) Busca até `MAX_CONTACTS` registros na tabela `contatos` (campos: nome, telefone).
3) Para cada contato, envia uma mensagem personalizada usando a Z-API.
4) Registra no log quantas mensagens foram enviadas com sucesso e quantas falharam.
"""

import os
import logging

import requests
from dotenv import load_dotenv
from supabase import create_client

# Carrega variáveis de ambiente do arquivo .env (se existir).
load_dotenv()

# Configura o logger para exibir timestamps, nível e mensagem.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# Credenciais/URLs necessárias para integração.
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE = os.getenv("ZAPI_INSTANCE")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

# Limite de contatos para envio em cada execução do script.
MAX_CONTACTS = 3


def buscar_contatos():
    """Busca contatos no Supabase.

    Espera que exista uma tabela `contatos` contendo os campos:
    - nome
    - telefone

    Returns:
        list[dict]: lista com itens no formato {"nome": ..., "telefone": ...}
    """

    # Cria o cliente do Supabase usando as credenciais vindas do .env.
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

    # Consulta apenas os campos necessários e limita a quantidade por execução.
    response = (
        supabase
        .table("contatos")
        .select("nome, telefone")
        .limit(MAX_CONTACTS)
        .execute()
    )

    # Garante retorno consistente: [] caso não haja dados.
    return response.data or []


def enviar_mensagem(telefone, nome):
    """Envia mensagem via Z-API (WhatsApp) para um telefone específico.

    Args:
        telefone (str): telefone no formato internacional sem '+' (ex.: 5511999990001)
        nome (str): nome usado na personalização da mensagem.

    Returns:
        bool: True se a requisição for bem-sucedida, False caso contrário.
    """

    # Endpoint da Z-API para envio de texto na instância configurada.
    url = (
        f"https://api.z-api.io/instances/{ZAPI_INSTANCE}"
        f"/token/{ZAPI_TOKEN}/send-text"
    )

    # Cabeçalhos exigidos pela API.
    headers = {
        "Content-Type": "application/json",
        "Client-Token": ZAPI_CLIENT_TOKEN,
    }

    # Corpo da requisição: telefone e mensagem personalizada.
    payload = {
        "phone": telefone,
        "message": f"Olá, {nome}, tudo bem com você?",
    }

    try:
        # timeout=10 evita travar indefinidamente caso a API não responda.
        response = requests.post(url, json=payload, headers=headers, timeout=10)

        # Levanta exceção para códigos HTTP de erro (4xx/5xx).
        response.raise_for_status()

        logging.info(f"Mensagem enviada para {nome}")
        return True

    except requests.exceptions.RequestException as erro:
        # Qualquer problema de rede/HTTP cai aqui (inclui timeouts).
        logging.error(f"Erro ao enviar mensagem para {nome}: {erro}")
        return False


def main():
    """Ponto de entrada do script.

    Fluxo:
    - Busca contatos no Supabase
    - Valida nome/telefone
    - Envia mensagens e contabiliza sucessos/falhas
    """

    # Recupera os contatos (até MAX_CONTACTS).
    contatos = buscar_contatos()

    # Se não houver contatos, encerra com log.
    if not contatos:
        logging.info("Nenhum contato encontrado.")
        return

    enviados = 0
    falhas = 0

    # Processa contato por contato.
    for contato in contatos:
        # Obtém campos com fallback e remove espaços extras.
        nome = contato.get("nome", "").strip()
        telefone = contato.get("telefone", "").strip()

        # Ignora registros incompletos (não faz sentido tentar enviar).
        if not nome or not telefone:
            logging.warning(f"Contato incompleto ignorado: {contato}")
            falhas += 1
            continue

        # Envia mensagem e atualiza contadores.
        if enviar_mensagem(telefone, nome):
            enviados += 1
        else:
            falhas += 1

    # Log final com o resumo da execução.
    logging.info(f"Finalizado: {enviados} enviados, {falhas} falhas.")



if __name__ == "__main__":
    main()