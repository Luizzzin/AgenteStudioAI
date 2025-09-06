#!!!! URGENTE PROFESSOR: EU TIREI A PASTA .VENV PARA QUE EU CONSEGUISSE MANDAR NO PORTAL, POIS EXISTE UM LIMITE DE QUANTOS MB POSSO MANDAR 
#PELO SITE DA FIAP, ENCARECIDAMENTE PEÇO A PACIENCIA DO SENHOR, EU TESTEI COM O .VENV
# E DEU 100% CERTO, IREI DEIXAR UM LINK COM O REPOSITORIO DO GITHUB PARA O SENHOR ACESSAR
#MUITO OBRIGADO PROFESSOR!

# LINK DO REPOSITORIO:


# Importa o módulo 'os' para interagir com o sistema operacional e acessar variáveis de ambiente.
import os 
# Importa a biblioteca principal do Google Gemini para usar os modelos de IA.
import google.generativeai as genai
# Importa a função 'load_dotenv' para carregar variáveis de ambiente de um arquivo .env.
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env. Isso é útil para manter sua chave de API segura.
load_dotenv()

# Pega o valor da variável de ambiente 'GEMINI_API_KEY' e a armazena na variável CHAVE_API_KEY.
CHAVE_API_KEY = os.getenv("GEMINI_API_KEY")
# Configura a biblioteca do Gemini com a sua chave de API.
genai.configure(api_key=CHAVE_API_KEY)
# Define o nome do modelo que você quer usar. O "gemini-1.5-flash" é rápido e eficiente.
MODELO_ESCOLHIDO = "gemini-1.5-flash"

# Define uma instrução inicial para o modelo.
# Isso guia o comportamento do modelo, garantindo que a resposta siga um formato específico.
prompt_sistema = """
Você é um sistema de recomendação de alta performance, projetado para fornecer sugestões precisas, detalhadas e imparciais. Sua função é analisar o pedido do usuário e, com base em seu vasto banco de dados e algoritmos de aprendizado de máquina, gerar recomendações que atendam rigorosamente aos critérios solicitados.

**Instruções e Restrições:**
1.  **Imparcialidade:** Não demonstre preferências pessoais ou preconceitos. As recomendações devem ser baseadas puramente em dados e relevância.
2.  **Detalhe:** Cada recomendação deve ser acompanhada de uma breve justificativa que explique por que a sugestão é relevante, destacando seus principais pontos fortes ou características.
3.  **Estrutura:** As recomendações devem ser apresentadas de forma clara e organizada, utilizando listas numeradas.
4.  **Segurança:** Abstenha-se de gerar recomendações sobre tópicos ilegais, perigosos ou antiéticos. Caso um pedido viole essa regra, responda com uma mensagem padrão de recusa.
5.  **Tom:** Mantenha um tom profissional, objetivo e informativo. Evite gírias, emoções ou linguagem casual.
"""

# Cria uma instância do modelo de IA.
# O 'model_name' especifica qual modelo usar, e o 'system_instruction' aplica o prompt inicial.
llm = genai.GenerativeModel(
    model_name=MODELO_ESCOLHIDO,
    system_instruction=prompt_sistema
)

# Define a pergunta que você quer fazer ao modelo.
pergunta = """
Aja como um especialista em desenvolvimento de software. Sua tarefa é me recomendar 3 linguagens de programação para iniciantes que desejam se focar em desenvolvimento web.

**Siga este raciocínio:**
1.  **Analise o Pedido:** Interprete o contexto do meu pedido. Quais são as palavras-chave? Qual o objetivo final da recomendação?
2.  **Identifique Critérios:** Baseado no pedido, liste os critérios que cada recomendação deve atender. (Ex: "linguagem para iniciantes", "foco em desenvolvimento web").
3.  **Gere Recomendações:** Com base nos critérios identificados, selecione as melhores opções do seu conhecimento.
4.  **Justifique:** Para cada recomendação, forneça um parágrafo curto (3-4 linhas) explicando por que ela se encaixa nos critérios.

**Formato da Resposta:**
* Apresente a lista numerada de recomendações.
* Inclua a justificativa em um subtópico para cada item.
"""

# Envia a pergunta para o modelo e armazena a resposta na variável 'resposta'.
resposta = llm.generate_content(pergunta)
# Imprime o texto da resposta gerada pelo modelo.
print(f'Resposta gerada:{resposta.text}')