from google.adk.agents.llm_agent import Agent
from trello import TrelloClient
from dotenv import load_dotenv
from datetime import datetime
from pathlib import Path
import os

ENV_FILE = Path(__file__).resolve().parent / ".env"
load_dotenv(ENV_FILE)

API_KEY = os.getenv("TRELLO_API_KEY")
API_SECRET = os.getenv("TRELLO_API_SECRET")
TOKEN = os.getenv("TRELLO_TOKEN")

BOARD_NAME = "DIO"

def obter_board():
    client = TrelloClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        token=TOKEN
    )

    boards = client.list_boards()

    board = next(
        (b for b in boards if b.name.lower() == "dio"),
        None
    )

    if not board:
        raise ValueError("Board 'Dio' não encontrado no Trello.")

    return client, board

def normalizar_texto(texto: str) -> str:
    return texto.strip().lower()


def get_temporal_context():
    """Retorna a data e hora atuais."""

    now = datetime.now()

    return now.strftime("%Y/%m/%d %H:%M:%S")


def get_trello_client():
    """Cria o cliente autenticado do Trello."""

    if not API_KEY or not API_SECRET or not TOKEN:
        raise ValueError(
            "Credenciais do Trello não configuradas."
        )

    return TrelloClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        token=TOKEN
    )


def get_board():
    """Localiza o board configurado."""

    client = get_trello_client()

    boards = client.list_boards()

    board = next(
        (board for board in boards if board.name == BOARD_NAME),
        None
    )

    if not board:
        raise ValueError(
            f"Board '{BOARD_NAME}' não encontrado."
        )

    return board


def adicionar_tarefa(
    nome_da_task: str,
    descricao_da_task: str,
    due_date: str = None
):
    try:
        client, board = obter_board()

        listas = board.list_lists()

        lista_destino = next(
            (
                lista
                for lista in listas
                if lista.name.strip().lower() in ["a fazer", "to do", "todo"]
            ),
            None
        )

        if not lista_destino:
            return "❌ Lista 'A fazer' não encontrada no board."

        lista_destino.add_card(
            name=nome_da_task,
            desc=descricao_da_task,
            due=due_date
        )

        return f"✅ Tarefa '{nome_da_task}' adicionada com sucesso."

    except Exception as e:
        return f"❌ Erro ao adicionar tarefa: {str(e)}"

def listar_tarefas(status: str = "todas"):
    try:
        client, board = obter_board()

        listas = board.list_lists()

        status = status.strip().lower()

        if status == "todas":
            listas_filtradas = listas

        elif status == "a fazer":
            listas_filtradas = [
                lista for lista in listas
                if lista.name.strip().lower() in ["a fazer", "to do", "todo"]
            ]

        elif status == "em andamento":
            listas_filtradas = [
                lista for lista in listas
                if lista.name.strip().lower() in ["em andamento", "doing"]
            ]

        elif status in ["concluido", "concluído"]:
            listas_filtradas = [
                lista for lista in listas
                if lista.name.strip().lower() in ["concluído", "concluido", "done"]
            ]

        else:
            return {
                "erro": "Status inválido. Use: todas, a fazer, em andamento ou concluído."
            }

        tarefas = []

        for lista in listas_filtradas:
            cards = lista.list_cards()

            for card in cards:
                tarefas.append({
                    "nome": card.name,
                    "descricao": card.desc,
                    "vencimento": card.due,
                    "status": lista.name,
                    "id": card.id
                })

        return tarefas

    except Exception as e:
        return {
            "erro": f"Erro ao listar tarefas: {str(e)}"
        }

def mudar_status_tarefa(nome_da_task: str, novo_status: str) -> str:
    try:
        client, board = obter_board()

        listas = board.list_lists()

        status_map = {
            "a fazer": ["a fazer", "to do", "todo"],
            "em andamento": ["em andamento", "doing"],
            "concluido": ["concluído", "concluido", "done"],
            "concluído": ["concluído", "concluido", "done"]
        }

        status_normalizado = novo_status.strip().lower()

        if status_normalizado not in status_map:
            return (
                "❌ Status inválido. "
                "Use: 'a fazer', 'em andamento' ou 'concluído'."
            )

        lista_destino = next(
            (
                lista
                for lista in listas
                if lista.name.strip().lower() in status_map[status_normalizado]
            ),
            None
        )

        if not lista_destino:
            return f"❌ Lista para o status '{novo_status}' não encontrada."

        card_encontrado = None
        lista_origem = None

        for lista in listas:
            for card in lista.list_cards():

                if card.name.strip().lower() == nome_da_task.strip().lower():
                    card_encontrado = card
                    lista_origem = lista
                    break

            if card_encontrado:
                break

        if not card_encontrado:
            return f"❌ Tarefa '{nome_da_task}' não encontrada."

        if lista_origem.id == lista_destino.id:
            return (
                f"ℹ️ A tarefa '{nome_da_task}' "
                f"já está em '{lista_destino.name}'."
            )

        card_encontrado.change_list(lista_destino.id)

        return (
            f"✅ Tarefa '{nome_da_task}' movida de "
            f"'{lista_origem.name}' para '{lista_destino.name}'."
        )

    except Exception as e:
        return f"❌ Erro ao alterar status: {str(e)}"
    

    

task_manager_agent = Agent(

    model="gemini-3.6-flash",

    name="task_manager_agent",

    description=(
        "Agente especializado em gerenciamento "
        "de tarefas e integração com Trello."
    ),

    instruction="""

Você é o Task Manager Agent.

Sua responsabilidade é gerenciar tarefas
utilizando o Trello.

Você possui as seguintes ferramentas:

- get_temporal_context
- adicionar_tarefa
- listar_tarefas
- mudar_status_tarefa

Quando o usuário solicitar uma nova tarefa:

1. Identifique o nome da tarefa.
2. Obtenha uma descrição quando necessário.
3. Solicite informações importantes que estejam faltando.
4. Utilize adicionar_tarefa.

Quando o usuário solicitar tarefas existentes:

Utilize listar_tarefas.

Quando o usuário quiser alterar o status:

Utilize mudar_status_tarefa.

Quando precisar da data ou hora atual:

Utilize get_temporal_context.

Nunca invente tarefas.

Nunca invente informações do Trello.

Nunca diga que uma tarefa foi criada ou alterada
sem que a ferramenta confirme a operação.

Se ocorrer um erro, informe claramente o problema.

""",

    tools=[
        get_temporal_context,
        adicionar_tarefa,
        listar_tarefas,
        mudar_status_tarefa
    ]
)