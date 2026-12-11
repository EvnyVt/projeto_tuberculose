# Modelagem Compartimental da Tuberculose

## Descrição

Este projeto apresenta uma simulação computacional da dinâmica epidemiológica da tuberculose por meio de um modelo compartimental baseado em equações diferenciais ordinárias.

O objetivo é investigar como mudanças nas taxas de diagnóstico e adesão ao tratamento podem influenciar a evolução da doença ao longo do tempo.

O projeto foi desenvolvido para a disciplina Mathematical-Computational Modeling Applied to Epidemiology.

## Modelo utilizado

O modelo é composto por sete compartimentos:

- S: indivíduos suscetíveis.
- L1: indivíduos com infecção latente recente.
- L2: indivíduos com infecção latente estabilizada.
- I: indivíduos com tuberculose ativa sem tratamento.
- T: indivíduos em tratamento.
- R: indivíduos recuperados.
- D: óbitos acumulados.

## Cenários simulados

São comparados cinco cenários:

1. Situação de referência.
2. Diagnóstico mais rápido.
3. Melhor adesão ao tratamento.
4. Pior adesão ao tratamento.
5. Combinação de diagnóstico mais rápido e melhor adesão.

## Tecnologias utilizadas

- Python
- NumPy
- Pandas
- Matplotlib
- SciPy

## Organização

```text
projeto-tuberculose/
├── main.py
├── requirements.txt
├── README.md
├── dados/
│   └── dados_historicos_brasil.csv
└── resultados/
```

## Como executar

### 1. Instalar o Python

É necessário ter Python instalado no computador.

### 2. Instalar as bibliotecas

Abra o terminal na pasta do projeto e execute:

```bash
pip install -r requirements.txt
```

### 3. Executar a simulação

No terminal, execute:

```bash
python main.py
```

### 4. Consultar os resultados

Os gráficos e tabelas serão salvos automaticamente na pasta `resultados`.

## Dados e limitações

A população inicial e os parâmetros utilizados na simulação são hipóteses simplificadoras para a análise de cenários.

Os dados históricos brasileiros são utilizados como contextualização epidemiológica e não significam que o modelo tenha sido calibrado ou validado para produzir previsões oficiais.

A simulação possui finalidade acadêmica e não substitui estudos epidemiológicos ou avaliações clínicas.

## Autoria

Projeto acadêmico desenvolvido para a disciplina Mathematical-Computational Modeling Applied to Epidemiology - 2026.2.
