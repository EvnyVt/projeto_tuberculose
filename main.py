
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

PASTA_RESULTADOS = "resultados"
PASTA_DADOS = "dados"

os.makedirs(PASTA_RESULTADOS, exist_ok=True)

# População inicial hipotética
S0 = 98000
L10 = 1000
L20 = 500
I0 = 300
T0 = 200
R0 = 0
D0 = 0

POPULACAO_INICIAL = S0 + L10 + L20 + I0 + T0 + R0

# Parâmetros do modelo
parametros = {
    "beta": 5.0,
    "u": 0.0826,
    "v": 0.872,
    "w": 0.0006,
    "m": 1 / 6,
    "s": 1 / 6,
    "tau": 4.0,
    "gamma": 2.0,
    "delta": 0.5038,
    "q": 0.10
}


def modelo_tuberculose(t, y, p):
    S, L1, L2, I, T, R, D = y

    N = S + L1 + L2 + I + T + R

    if N <= 0:
        N = 1

    beta = p["beta"]
    u = p["u"]
    v = p["v"]
    w = p["w"]
    m = p["m"]
    s = p["s"]
    tau = p["tau"]
    gamma = p["gamma"]
    delta = p["delta"]
    q = p["q"]

    # Taxa de transmissão
    forca_infeccao = beta * (I + q * T) / N

    novas_infeccoes = forca_infeccao * S
    progressao = u * L1
    estabilizacao = v * L1
    reativacao = w * L2

    diagnosticos = tau * I
    mortes = m * I
    recuperacao_natural = s * I

    curas = gamma * T
    interrupcoes = delta * T

    dS = -novas_infeccoes
    dL1 = novas_infeccoes - progressao - estabilizacao
    dL2 = estabilizacao - reativacao
    dI = (
        progressao + reativacao + interrupcoes
        - diagnosticos - mortes - recuperacao_natural
    )
    dT = diagnosticos - curas - interrupcoes
    dR = curas + recuperacao_natural
    dD = mortes

    return [dS, dL1, dL2, dI, dT, dR, dD]


def executar_simulacao(nome, p):
    condicoes_iniciais = [S0, L10, L20, I0, T0, R0, D0]

    tempo = np.linspace(0, 10, 401)

    solucao = solve_ivp(
        modelo_tuberculose,
        [0, 10],
        condicoes_iniciais,
        args=(p,),
        t_eval=tempo,
        method="RK45",
        rtol=1e-7,
        atol=1e-8
    )

    if not solucao.success:
        raise RuntimeError(
            f"Erro na simulação {nome}: {solucao.message}"
        )

    resultado = pd.DataFrame({
        "ano": solucao.t,
        "suscetiveis": solucao.y[0],
        "latentes_recentes": solucao.y[1],
        "latentes_estabilizados": solucao.y[2],
        "ativos_sem_tratamento": solucao.y[3],
        "em_tratamento": solucao.y[4],
        "recuperados": solucao.y[5],
        "obitos": solucao.y[6]
    })

    resultado["cenario"] = nome

    return resultado


# Cenários comparados
cenarios = {
    "Referencia": parametros.copy(),

    "Diagnostico mais rapido": {
        **parametros,
        "tau": parametros["tau"] * 1.5
    },

    "Melhor adesao": {
        **parametros,
        "delta": parametros["delta"] * 0.5
    },

    "Pior adesao": {
        **parametros,
        "delta": parametros["delta"] * 1.5
    },

    "Diagnostico e adesao melhores": {
        **parametros,
        "tau": parametros["tau"] * 1.5,
        "delta": parametros["delta"] * 0.5
    }
}


def carregar_dados_historicos():
    caminho = os.path.join(
        PASTA_DADOS,
        "dados_historicos_brasil.csv"
    )

    if not os.path.exists(caminho):
        print(
            "\nArquivo histórico não encontrado. "
            "A simulação continuará normalmente."
        )
        return None

    dados = pd.read_csv(caminho)

    colunas = {"ano", "casos_novos", "incidencia_100mil"}

    if not colunas.issubset(dados.columns):
        raise ValueError(
            "O CSV precisa conter as colunas: "
            "ano, casos_novos, incidencia_100mil."
        )

    return dados


def gerar_graficos(resultados):
    # Gráfico de indivíduos com tuberculose ativa
    plt.figure(figsize=(10, 6))

    for nome, dados in resultados.items():
        plt.plot(
            dados["ano"],
            dados["ativos_sem_tratamento"],
            label=nome
        )

    plt.title("Tuberculose ativa sem tratamento")
    plt.xlabel("Tempo (anos)")
    plt.ylabel("Número de indivíduos")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        os.path.join(PASTA_RESULTADOS, "tuberculose_ativa.png")
    )
    plt.close()

    # Gráfico de indivíduos em tratamento
    plt.figure(figsize=(10, 6))

    for nome, dados in resultados.items():
        plt.plot(
            dados["ano"],
            dados["em_tratamento"],
            label=nome
        )

    plt.title("Indivíduos em tratamento")
    plt.xlabel("Tempo (anos)")
    plt.ylabel("Número de indivíduos")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        os.path.join(PASTA_RESULTADOS, "em_tratamento.png")
    )
    plt.close()

    # Gráfico de óbitos acumulados
    plt.figure(figsize=(10, 6))

    for nome, dados in resultados.items():
        plt.plot(
            dados["ano"],
            dados["obitos"],
            label=nome
        )

    plt.title("Óbitos acumulados no modelo")
    plt.xlabel("Tempo (anos)")
    plt.ylabel("Número acumulado de óbitos")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        os.path.join(PASTA_RESULTADOS, "obitos_acumulados.png")
    )
    plt.close()


def main():
    print("=" * 55)
    print("SIMULACAO COMPARTIMENTAL DA TUBERCULOSE")
    print("=" * 55)

    resultados = {}
    resumo = []

    for nome, p in cenarios.items():
        resultado = executar_simulacao(nome, p)
        resultados[nome] = resultado

        resumo.append({
            "cenario": nome,
            "ativos_ano_10": resultado[
                "ativos_sem_tratamento"
            ].iloc[-1],
            "tratamento_ano_10": resultado[
                "em_tratamento"
            ].iloc[-1],
            "obitos_ano_10": resultado[
                "obitos"
            ].iloc[-1]
        })

    tabela = pd.DataFrame(resumo)

    tabela.to_csv(
        os.path.join(PASTA_RESULTADOS, "resumo_cenarios.csv"),
        index=False
    )

    dados_completos = pd.concat(
        resultados.values(),
        ignore_index=True
    )

    dados_completos.to_csv(
        os.path.join(PASTA_RESULTADOS, "simulacoes_completas.csv"),
        index=False
    )

    gerar_graficos(resultados)

    print("\nRESULTADOS APOS 10 ANOS")
    print(tabela.round(2).to_string(index=False))

    dados_historicos = carregar_dados_historicos()

    if dados_historicos is not None:
        print("\nDADOS HISTORICOS DO BRASIL")
        print(dados_historicos.to_string(index=False))

    print("\nArquivos gerados na pasta resultados:")
    print("- resumo_cenarios.csv")
    print("- simulacoes_completas.csv")
    print("- tuberculose_ativa.png")
    print("- em_tratamento.png")
    print("- obitos_acumulados.png")


if __name__ == "__main__":
    main()
