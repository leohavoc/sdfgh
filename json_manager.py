import json
import threading
import os

# Diretório base do projeto
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

CONTAS_FILE = os.path.join(BASE_DIR, "data", "contas.json")
CONTAS_MISTAS_FILE = os.path.join(BASE_DIR, "data", "contas_mistas.json")
CONTAS_REBIRTH_FILE = os.path.join(BASE_DIR, "data", "contas_rebirth.json")
CONTAS_EVENTO_FILE = os.path.join(BASE_DIR, "data", "contas_evento.json")
CONTAS_PRONTAS_FILE = os.path.join(BASE_DIR, "data", "contas_prontas.json")
TAREFAS_FILE = os.path.join(BASE_DIR, "data", "tarefas.json")
_lock = threading.Lock()

def inicializar_json(ler_func=None, salvar_func=None, chave=None, valor_inicial=None):
    """
    Versão genérica da função de inicialização que pode ser usada com qualquer arquivo JSON.
    Se não forem fornecidos parâmetros, inicializa todos os arquivos padrão.
    """
    if ler_func is None:
        # Inicialização padrão de todos os arquivos
        inicializar_todos_arquivos()
    else:
        # Inicialização específica usando as funções fornecidas
        try:
            data = ler_func()
            if chave not in data or not isinstance(data[chave], list):
                data[chave] = valor_inicial if valor_inicial is not None else []
                salvar_func(data)
        except:
            # Se houve erro ao ler, cria arquivo com estrutura inicial
            data_inicial = {chave: valor_inicial if valor_inicial is not None else []}
            salvar_func(data_inicial)

def inicializar_todos_arquivos():
    """
    Verifica se os arquivos .json existem. Se não, cria.
    """
    with _lock:
        # Garante que contas.json existe
        if not os.path.exists(CONTAS_FILE):
            with open(CONTAS_FILE, 'w', encoding='utf-8') as f:
                json.dump({"contas": []}, f, indent=2, ensure_ascii=False)
            print(f"[JSON Manager] Arquivo '{CONTAS_FILE}' criado.")
        
        # Garante que contas_mistas.json existe
        if not os.path.exists(CONTAS_MISTAS_FILE):
            with open(CONTAS_MISTAS_FILE, 'w', encoding='utf-8') as f:
                json.dump({"contas_mistas": []}, f, indent=2, ensure_ascii=False)
            print(f"[JSON Manager] Arquivo '{CONTAS_MISTAS_FILE}' criado.")

        # Garante que contas_rebirth.json existe
        if not os.path.exists(CONTAS_REBIRTH_FILE):
            with open(CONTAS_REBIRTH_FILE, 'w', encoding='utf-8') as f:
                json.dump({"contas_rebirth": []}, f, indent=2, ensure_ascii=False)
            print(f"[JSON Manager] Arquivo '{CONTAS_REBIRTH_FILE}' criado.")

        if not os.path.exists(CONTAS_EVENTO_FILE):
            with open(CONTAS_EVENTO_FILE, 'w', encoding='utf-8') as f:
                json.dump({"contas_evento": []}, f, indent=2, ensure_ascii=False)
            print(f"[JSON Manager] Arquivo '{CONTAS_EVENTO_FILE}' criado.")

        if not os.path.exists(CONTAS_PRONTAS_FILE):
            with open(CONTAS_PRONTAS_FILE, 'w', encoding='utf-8') as f:
                json.dump({"contas_prontas": []}, f, indent=2, ensure_ascii=False)
            print(f"[JSON Manager] Arquivo '{CONTAS_PRONTAS_FILE}' criado.")
        
        # Garante que tarefas.json existe
        if not os.path.exists(TAREFAS_FILE):
            with open(TAREFAS_FILE, 'w', encoding='utf-8') as f:
                json.dump({"tarefas": []}, f, indent=2, ensure_ascii=False)
            print(f"[JSON Manager] Arquivo '{TAREFAS_FILE}' criado.")


def ler_contas():
    """
    Lê os dados do arquivo contas.json de forma segura.
    Retorna um dicionário com os dados.
    """
    with _lock:
        try:
            with open(CONTAS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"contas": []}

def salvar_contas(data):
    """
    Salva os dados no arquivo contas.json de forma segura.
    """
    with _lock:
        with open(CONTAS_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

# --- Novas Funções para Gerenciar Tarefas ---

def ler_tarefas():
    """Lê as tarefas do arquivo tarefas.json."""
    with _lock:
        try:
            with open(TAREFAS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"tarefas": []}

def salvar_tarefas(data):
    """Salva as tarefas no arquivo tarefas.json."""
    with _lock:
        with open(TAREFAS_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

def adicionar_tarefa(tipo, dados):
    """Adiciona uma nova tarefa ao arquivo tarefas.json."""
    data = ler_tarefas()
    nova_tarefa = {
        "tipo": tipo,
        "dados": dados,
        "timestamp": __import__('time').time()
    }
    data["tarefas"].append(nova_tarefa)
    salvar_tarefas(data)

def remover_primeira_tarefa():
    """Remove a primeira tarefa da lista."""
    data = ler_tarefas()
    if data["tarefas"]:
        data["tarefas"].pop(0)
        salvar_tarefas(data)

def obter_primeira_tarefa():
    """Obtém a primeira tarefa da lista sem removê-la."""
    data = ler_tarefas()
    return data["tarefas"][0] if data["tarefas"] else None

# --- Funções para Contas Mistas ---

def ler_contas_mistas():
    """Lê as contas mistas do arquivo contas_mistas.json."""
    with _lock:
        try:
            with open(CONTAS_MISTAS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"contas_mistas": []}

def salvar_contas_mistas(data):
    """Salva as contas mistas no arquivo contas_mistas.json."""
    with _lock:
        with open(CONTAS_MISTAS_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

# --- Funções para Contas Rebirth ---

def ler_contas_rebirth():
    """Lê as contas rebirth do arquivo contas_rebirth.json."""
    with _lock:
        try:
            with open(CONTAS_REBIRTH_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"contas_rebirth": []}

def salvar_contas_rebirth(data):
    """Salva as contas rebirth no arquivo contas_rebirth.json."""
    with _lock:
        with open(CONTAS_REBIRTH_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            
# --- Funções para Contas de Evento ---

def ler_contas_evento():
    """Lê as contas de evento do arquivo contas_evento.json."""
    with _lock:
        try:
            with open(CONTAS_EVENTO_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"contas_evento": []}

def salvar_contas_evento(data):
    """Salva as contas de evento no arquivo contas_evento.json."""
    with _lock:
        with open(CONTAS_EVENTO_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

# --- Funções para Contas Prontas ---

def ler_contas_prontas():
    """Lê as contas prontas do arquivo contas_prontas.json."""
    with _lock:
        try:
            with open(CONTAS_PRONTAS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"contas_prontas": []}

def salvar_contas_prontas(data):
    """Salva as contas prontas no arquivo contas_prontas.json."""
    with _lock:
        with open(CONTAS_PRONTAS_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
