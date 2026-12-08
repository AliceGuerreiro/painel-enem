# Painel de Aprendizagem — Enem

Protótipo demonstrativo em Python para explorar indicadores de acertos
por habilidade e comparar duas escolas e suas turmas.

Desenvolvido por Alice Moda Guerreiro como exercício de implementação
relacionado ao seu projeto de mestrado em Computação Aplicada na UFMS.

> Todos os dados são fictícios. Os indicadores não representam resultados
> da pesquisa, diagnósticos reais ou conclusões sobre escolas e estudantes.

## Objetivo

Demonstrar uma ferramenta de visualização que ajude a explorar
dificuldades de aprendizagem e apoiar discussões sobre planejamento
pedagógico na preparação para o Enem.

Nesta versão, o indicador apresentado é o percentual de acertos.
Ainda não há uma referência criterial validada para calcular lacunas
de aprendizagem.

## Funcionalidades

- Filtros por escola e turma.
- Contagem de estudantes no recorte selecionado.
- Percentual geral de acertos.
- Comparação visual por habilidade, com cores fixas por escola.
- Tabela ordenada do menor para o maior percentual de acertos.
- Exportação dos resultados filtrados em CSV.
- Tratamento de seleções vazias.
- Gráfico com fundo escuro e escala de 0 a 100%.

## Dados demonstrativos

A base contém 60 estudantes fictícios, distribuídos em duas escolas
e duas turmas por escola, totalizando 240 registros.

Cada registro representa o resultado de um estudante em uma das
quatro habilidades demonstrativas:

- Interpretação de texto.
- Leitura de gráficos.
- Porcentagem.
- Probabilidade.

Os estudantes usam identificadores fictícios, sem nomes ou dados
pessoais reais. As habilidades são categorias ilustrativas e não
constituem uma matriz oficial validada do Enem.

## Tecnologias

- Python
- Pandas
- Matplotlib
- Streamlit
- GitHub
- Streamlit Community Cloud

## Arquivos

| Arquivo | Finalidade |
| --- | --- |
| painel_online.py | Código do painel |
| dados_enem_ficticios.csv | Base de dados simulados |
| requirements.txt | Bibliotecas necessárias |

## Como executar

Instale o Python e, dentro da pasta do projeto, execute:

    python -m venv .venv

No Windows, instale as dependências:

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Inicie o painel:

    .\.venv\Scripts\python.exe -m streamlit run painel_online.py --server.address 127.0.0.1

Mantenha os três arquivos do projeto na mesma pasta.

## Cálculo dos indicadores

Percentual de acertos:

    100 × soma dos acertos / soma das questões respondidas

O painel recalcula os indicadores conforme os filtros.
A contagem de estudantes considera identificadores únicos,
evitando contar o mesmo estudante uma vez por habilidade.

## Hospedagem e acesso

A versão online está hospedada no Streamlit Community Cloud
e foi configurada com acesso restrito.

O repositório é público para apresentação do código no portfólio.
A visibilidade do código e o acesso ao aplicativo são configurações
independentes.

## Etapa de aprendizado com Azure

Uma versão local anterior utilizou Azure Blob Storage para armazenar
o CSV e autenticação Microsoft Entra ID para leitura com Python.

A versão publicada neste repositório lê o CSV da própria pasta
e não depende do Azure.

## Verificações realizadas

Testes manuais confirmaram:

- Carregamento dos dados e exibição do painel.
- Filtros com 60 estudantes no total, 30 por escola e 15 por turma.
- Atualização dos indicadores conforme os filtros.
- Mensagem orientativa quando não há seleção.
- Cores consistentes para cada escola.
- Exportação em CSV com identificação dos dados fictícios.
- Acesso pela conta proprietária e bloqueio em janela anônima.

## Limitações

Este é um protótipo com dados simulados. Não foram implementados
instrumento diagnóstico validado, corte por Angoff, análise
psicométrica ou avaliação de usabilidade com participantes.

Os percentuais não permitem inferências causais, generalizações
ou classificação de escolas. O uso com dados reais exigirá
planejamento ético, proteção de dados e validação metodológica.
