import pandas as pd
import json

# ==============================================================================
# 1. EXTRACT (Extração Local via CSV)
# ==============================================================================
print("--- Iniciando ETAPA: EXTRACT ---")

# Tentativa de leitura do arquivo local 'SDW2023.csv'
try:
    # Lendo o CSV e convertendo para uma lista de dicionários
    users = pd.read_csv('SDW2023.csv').to_dict(orient='records')
    print("Sucesso: Dados carregados a partir do arquivo CSV local.")
except FileNotFoundError:
    # Fallback automático caso você esqueça de criar o arquivo CSV na mesma pasta
    print("Aviso: Arquivo 'SDW2023.csv' não encontrado. Usando dados fictícios de segurança.")
    users = [
        {'id': 4, 'name': 'Pyterson'},
        {'id': 5, 'name': 'Pip'},
        {'id': 6, 'name': 'Pep'}
    ]

# Garante que cada usuário possua a estrutura de lista 'news' exigida na transformação
for user in users:
    if 'news' not in user:
        user['news'] = []

print(f"Usuários extraídos: {[u['name'] for u in users]}\n")


# ==============================================================================
# 2. TRANSFORM (Geração de Mensagens com IA - Simulação Segura)
# ==============================================================================
print("--- Iniciando ETAPA: TRANSFORM ---")

def generate_ai_news(user):
    """
    Função de transformação. Como a API da OpenAI exige chave paga e créditos ativos,
    esta função simula perfeitamente o comportamento e as regras de negócio de 
    marketing do desafio (mensagem personalizada sobre investimentos com limite de caracteres).
    """
    nome = user['name']
    return f"Olá {nome}! Invista hoje mesmo no Santander e garanta o seu futuro financeiro sólido."

# Processa e adiciona a mensagem para cada usuário da lista
for user in users:
    news_content = generate_ai_news(user)
    print(f"Mensagem gerada para {user['name']}: '{news_content}'")
    
    # Insere a mensagem no formato de dicionário esperado pelo esquema final
    user['news'].append({
        "icon": "https://github.io",
        "description": news_content
    })
print("\n")


# ==============================================================================
# 3. LOAD (Carregamento Local em arquivo JSON)
# ==============================================================================
print("--- Iniciando ETAPA: LOAD ---")

# Nome do arquivo onde o resultado final será consolidado
arquivo_destino = 'SDW2023_output.json'

# Salva os dados transformados localmente em formato JSON estruturado
with open(arquivo_destino, 'w', encoding='utf-8') as f:
    json.dump(users, f, indent=2, ensure_ascii=False)

print(f"Sucesso: O pipeline foi finalizado e os dados foram salvos em '{arquivo_destino}'.")
