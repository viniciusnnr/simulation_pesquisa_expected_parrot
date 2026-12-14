# Pesquisa sobre recebimento de encomendas

O questionário investiga dificuldades de entrega domiciliar e disposição para usar um aplicativo que permita guardar encomendas no endereço de outra pessoa até a retirada.

## Estrutura e fluxo

Na raiz de `~/pesquisa/`, `pesquisa.py` contém todo o experimento.

1. Cria quatro agentes que moram em casas. Os perfis são estudante de 21 anos, funcionário de 35, aposentado de 65 e trabalhador autônomo de 35.
2. Apresenta cinco questões de múltipla escolha sobre novas tentativas de entrega, disponibilidade em casa, alternativas de recebimento, desistência de compras e intenção de usar o aplicativo. Cada questão tem acesso às respostas anteriores.
3. Solicita 25 repetições por perfil com um objeto de cache local do EDSL. Seleciona os campos da tabela, exporta o CSV e exibe a tabela e a contagem de entrevistas.

## Resultados

O EDSL grava `resultados.csv` diretamente no diretório de trabalho, sem criar uma subpasta de resultados. São esperados 100 registros (4 × 25), com iteração, idade, ocupação, tipo de moradia e respostas de q1 a q5. A exportação ocorre ao final. Não há retomada por entrevista. Guarde o CSV anterior em outro local antes de repetir a pesquisa, pois a nova gravação usa o mesmo nome.

## Controle de requisições

O código configura 15 requisições e 250.000 tokens por minuto. O script não implementa uma rotina própria de novas tentativas. Se uma falha interromper a coleta antes da exportação, o CSV poderá não ser atualizado.

## Ambiente e instalação

O projeto usa CPython 3.12.16, EDSL 1.0.9 e o SDK google-genai 3.6.1. O arquivo `requirements.txt` fixa as versões diretas e transitivas. A pasta `.venv/` isola os pacotes. O `.gitignore` exclui credenciais, ambientes, caches, temporários e resultados. Este `README.md` documenta o procedimento.

O ambiente entregue já está instalado. Para recriá-lo em uma cópia limpa com uv e a mesma versão do Python, execute os comandos abaixo. Para usar o ambiente existente, execute apenas cd e source.

```bash
cd ~/pesquisa
uv venv --python 3.12.16 .venv
source .venv/bin/activate
uv pip install -r requirements.txt
uv pip check
```

## Credencial e execução

O arquivo local `.env` já contém a configuração copiada. Para obter outra chave, entre no [Google AI Studio](https://aistudio.google.com/apikey), abra a área de chaves de API, escolha ou crie um projeto do Google Cloud e gere uma chave. Edite o arquivo `.env` na raiz e substitua o marcador abaixo pelo valor privado.

```dotenv
GOOGLE_API_KEY=sua_chave_aqui
```

Execute na raiz para que o EDSL encontre o arquivo e os caminhos de saída sejam previsíveis. O comando abaixo inicia chamadas potencialmente tarifadas. Importar o script também inicia a execução.

```bash
python pesquisa.py
```

## Limites e reprodutibilidade

O EDSL desativa a inferência e o cache remotos da própria plataforma. As solicitações seguem para o modelo `gemini-3.5-flash-lite` do Google. Os limites definidos no código não garantem cotas. Verifique disponibilidade, limites diários e custos do projeto antes de executar.

O ambiente preserva o SDK original. O extra opcional `edsl[inference]` declara google-genai abaixo de 2.0.0, enquanto este projeto instala o SDK separadamente na versão 3.6.1. A compatibilidade com o serviço ao vivo permanece sem validação.

Registre a data, a versão dos fontes, as dependências e o modelo junto com cada CSV. Não há semente fixa no script. Atualizações do serviço e variações na geração podem alterar as respostas. A memória pode influenciar respostas posteriores. As repetições dos mesmos perfis não equivalem a participantes independentes. Os resultados refletem os perfis escolhidos e os vieses do modelo e não permitem estimar prevalência ou adesão real na população.

# simulation_pesquisa_expected_parrot
