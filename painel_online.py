from io import BytesIO

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Painel Enem", layout="wide")
st.title("Painel de aprendizagem — Enem")
st.warning("DADOS FICTÍCIOS: demonstração sem resultados de pesquisa.")

from pathlib import Path

caminho_csv = Path(__file__).parent / "dados_enem_ficticios.csv"
dados = pd.read_csv(caminho_csv, encoding="utf-8-sig")

st.sidebar.header("Filtros")
escolas = st.sidebar.multiselect(
    "Escolas",
    options=sorted(dados["escola"].unique()),
    default=sorted(dados["escola"].unique()),
)

turmas = st.sidebar.multiselect(
    "Turmas",
    options=sorted(dados["turma"].unique()),
    default=sorted(dados["turma"].unique()),
)

recorte = dados[dados["escola"].isin(escolas) & dados["turma"].isin(turmas)]

if recorte.empty:
    st.info("Selecione pelo menos uma escola e uma turma.")
    st.stop()

total = recorte["questoes_respondidas"].sum()
percentual = 100 * recorte["acertos"].sum() / total

coluna1, coluna2, coluna3 = st.columns(3)
coluna1.metric("Estudantes", recorte["estudante_id"].nunique())
coluna2.metric("Escolas selecionadas", recorte["escola"].nunique())
coluna3.metric("Acertos no recorte", f"{percentual:.1f}%")

resumo = recorte.groupby(["habilidade_demonstrativa", "escola"])[
    ["acertos", "questoes_respondidas"]
].sum()

resumo["Acertos (%)"] = (
    100 * resumo["acertos"] / resumo["questoes_respondidas"]
).round(1)

st.subheader("Comparação por habilidade")
import matplotlib.pyplot as plt

comparacao = resumo["Acertos (%)"].unstack("escola")

fig, ax = plt.subplots(figsize=(11, 5))
fig.patch.set_facecolor("#171612")
ax.set_facecolor("#171612")
ax.tick_params(colors="white")
ax.xaxis.label.set_color("white")

for borda in ax.spines.values():
    borda.set_color("#555555")
comparacao.plot.barh(
    ax=ax,
       color=[
        {"Escola 1": "#2563eb", "Escola 2": "#f59e0b"}[escola]
        for escola in comparacao.columns
    ],
)

ax.set_xlim(0, 100)
ax.set_xlabel("Acertos (%)")
ax.set_ylabel("")
legenda = ax.legend(
    title="Escola",
    facecolor="#171612",
    edgecolor="#555555",
    labelcolor="white",
)
legenda.get_title().set_color("white")

for barras in ax.containers:
    ax.bar_label(barras, fmt="%.1f%%", padding=3, color="white")

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.subheader("Planejamento pedagógico")
st.caption(
    "Explore as habilidades com menor percentual de acertos. "
    "Os valores são simulados e não constituem diagnóstico."
)

prioridades = recorte.groupby("habilidade_demonstrativa")[
    ["acertos", "questoes_respondidas"]
].sum()

prioridades["Acertos (%)"] = (
    100 * prioridades["acertos"] / prioridades["questoes_respondidas"]
).round(1)

st.dataframe(prioridades[["Acertos (%)"]].sort_values("Acertos (%)"))

st.download_button(
    label="Baixar resultados filtrados (CSV)",
    data=(
        resumo.reset_index()
        .rename(
            columns={
                "habilidade_demonstrativa": "Habilidade",
                "escola": "Escola",
                "acertos": "Acertos",
                "questoes_respondidas": "Questões respondidas",
            }
        )
        .assign(Origem="DADOS FICTÍCIOS — sem resultados de pesquisa")
        .to_csv(index=False, sep=";")
        .encode("utf-8-sig")
    ),
    file_name="resultados_enem_ficticios.csv",
    mime="text/csv",
)
