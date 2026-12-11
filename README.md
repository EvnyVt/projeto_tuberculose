# Modelagem Compartimental da Tuberculose

Projeto acadêmico de simulação da dinâmica epidemiológica da tuberculose por meio de um modelo compartimental com equações diferenciais ordinárias.

O objetivo é explorar como alterações hipotéticas na velocidade do diagnóstico e na interrupção do tratamento podem modificar a evolução dos compartimentos epidemiológicos ao longo de dez anos.

## Modelo

O modelo possui sete compartimentos:

- **S:** indivíduos suscetíveis;
- **L1:** indivíduos com infecção latente recente;
- **L2:** indivíduos com infecção latente estabilizada;
- **I:** indivíduos com tuberculose ativa sem tratamento;
- **T:** indivíduos em tratamento;
- **R:** indivíduos recuperados;
- **D:** óbitos acumulados no modelo.

## Cenários

O programa compara cinco cenários:

1. Referência;
2. Diagnóstico mais rápido;
3. Melhor adesão ao tratamento;
4. Pior adesão ao tratamento;
5. Diagnóstico mais rápido combinado com melhor adesão.

## Estrutura dos arquivos

```text
projeto_tuberculose/
├── main.py
├── README.md
├── requirements.txt
├── prompt_ia.txt
├── dados/
│   └── dados_historicos_brasil.csv
└── resultados/
    ├── resumo_cenarios.csv
    ├── simulacoes_completas.csv
    ├── tuberculose_ativa.png
    ├── em_tratamento.png
    └── obitos_acumulados.png
```

Os arquivos da pasta `resultados/` são gerados pelo programa quando a simulação é executada. Caso não estejam no repositório, execute o programa para criá-los.

## Requisitos

- Python 3
- NumPy
- Pandas
- Matplotlib
- SciPy

## Como executar

Abra o terminal na pasta do projeto e instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a simulação:

```bash
python main.py
```

As tabelas e os gráficos serão salvos na pasta `resultados/`.

## Dados históricos

O arquivo `dados/dados_historicos_brasil.csv` contém casos novos e coeficientes de incidência de tuberculose no Brasil, de 2014 a 2025.

**Fonte:** Ministério da Saúde, *Boletim Epidemiológico de Tuberculose – Número Especial*, março de 2026, tabela de notificações de pessoas com tuberculose. Os valores históricos desta versão foram atualizados para corresponder à série apresentada no boletim.

Documento oficial:
https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/boletins/epidemiologicos/especiais/2026/boletim-epidemiologico-de-tuberculose-numero-especial-mar-2026.pdf

Os dados históricos são utilizados para contextualização epidemiológica. Eles não foram utilizados para calibrar o modelo e não significam que a simulação produza previsões oficiais para o Brasil.

## Limitações

A população inicial é sintética e os parâmetros de transmissão, diagnóstico e infectividade durante o tratamento incluem hipóteses simplificadoras. Os resultados devem ser interpretados como uma comparação exploratória de cenários matemáticos, não como previsão epidemiológica ou avaliação clínica.

O modelo não representa explicitamente todas as diferenças demográficas, sociais e clínicas relacionadas à tuberculose.

## Artigo científico

O artigo científico será entregue separadamente, conforme a organização definida para a atividade. O link do artigo pode ser informado na planilha de entrega, sem necessidade de incluir o arquivo do artigo neste repositório.

## Registro de uso de inteligência artificial

O arquivo `prompt_ia.txt` reúne uma versão consolidada dos principais pedidos utilizados como apoio ao desenvolvimento. Ele informa que não se trata de uma transcrição literal e integral de todas as conversas.

## Autoria

Projeto acadêmico desenvolvido para a disciplina de Modelagem Matemático-Computacional Aplicada à Epidemiologia – 2026.2.
