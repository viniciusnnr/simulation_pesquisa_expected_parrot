from edsl import (
    Model,
    Agent,
    AgentList,
    QuestionMultipleChoice,
    Survey,
    Cache
)

# CONFIGURAÇÕES

REPETICOES = 25

modelo = Model(
    "gemini-3.5-flash-lite",
    service_name="google"
)

modelo.rpm = 15
modelo.tpm = 250000


# AGENTES

agentes = AgentList([
    Agent(traits={
        "idade": 21,
        "ocupacao": "Estudante universitário",
        "tipo_moradia": "Casa"
    }),

    Agent(traits={
        "idade": 35,
        "ocupacao": "Funcionário",
        "tipo_moradia": "Casa"
    }),

    Agent(traits={
        "idade": 65,
        "ocupacao": "Aposentado",
        "tipo_moradia": "Casa"
    }),

    Agent(traits={
        "idade": 35,
        "ocupacao": "Trabalhador autônomo",
        "tipo_moradia": "Casa"
    })
])


# PERGUNTAS

q1 = QuestionMultipleChoice(
    question_name="q1",
    question_text=(
        "Nos últimos 12 meses, alguma encomenda sua "
        "precisou de uma nova tentativa de entrega porque "
        "não havia alguém disponível para recebê-la?"
    ),
    question_options=[
        "Sim",
        "Não",
        "Não me recordo"
    ]
)

q2 = QuestionMultipleChoice(
    question_name="q2",
    question_text=(
        "Quando realiza compras pela internet, com que "
        "frequência existe alguém disponível em sua "
        "residência para receber encomendas?"
    ),
    question_options=[
        "Sempre",
        "Frequentemente",
        "Às vezes",
        "Raramente",
        "Nunca",
        "Não realizo compras pela internet"
    ]
)

q3 = QuestionMultipleChoice(
    question_name="q3",
    question_text=(
        "Quando você não está disponível para receber "
        "uma encomenda, qual alternativa normalmente utiliza?"
    ),
    question_options=[
        "Solicito que um familiar receba",
        "Solicito que um vizinho receba",
        "Utilizo um ponto de retirada",
        "Aguardo uma nova tentativa de entrega",
        "Não enfrento essa situação",
        "Outra alternativa"
    ]
)

q4 = QuestionMultipleChoice(
    question_name="q4",
    question_text=(
        "Nos últimos 12 meses, você deixou de realizar "
        "uma compra pela internet por não ter alguém "
        "disponível para receber a encomenda?"
    ),
    question_options=[
        "Sim",
        "Não",
        "Não me recordo"
    ]
)

q5 = QuestionMultipleChoice(
    question_name="q5",
    question_text=(
        "Você utilizaria um aplicativo que permite "
        "receber e armazenar suas encomendas no endereço "
        "de outra pessoa até que possa retirá-las?"
    ),
    question_options=[
        "Certamente não utilizaria",
        "Provavelmente não utilizaria",
        "Não sei se utilizaria",
        "Provavelmente utilizaria",
        "Certamente utilizaria"
    ]
)


# QUESTIONÁRIO

perguntas = [q1, q2, q3, q4, q5]

questionario = Survey(perguntas)

# Permite ao agente considerar suas respostas anteriores
for i in range(len(perguntas)):
    for anterior in perguntas[:i]:
        questionario.add_targeted_memory(
            perguntas[i], anterior
        )


# EXECUÇÃO

resultados = questionario.by(agentes).by(modelo).run(
    n=REPETICOES,
    cache=Cache(),
    disable_remote_cache=True,
    disable_remote_inference=True,
    progress_bar=True
)


# RESULTADOS

tabela = resultados.select(
    "iteration.iteration",
    "agent.idade",
    "agent.ocupacao",
    "agent.tipo_moradia",
    "answer.q1",
    "answer.q2",
    "answer.q3",
    "answer.q4",
    "answer.q5"
)

tabela.to_csv("resultados.csv")
tabela.print()

print("Pesquisa finalizada!")
print("Entrevistas registradas:", len(resultados))
print("Resultados salvos em resultados.csv")