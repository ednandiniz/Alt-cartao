import matplotlib.pyplot as plt
import math

def calcular_plano(principal, bobina, comprimento_bobina, qtde_folhas):

    gramatura_original = 250
    gramatura_alternativa = 250

    # =========================
    # CÁLCULOS INICIAIS
    # =========================

    peso_liquido_original = (principal * comprimento_bobina * gramatura_original * qtde_folhas) / 10000000
    peso_bruto_original = peso_liquido_original * 1.022

    qtd_principal = int(bobina // principal)
    largura_ocupada = qtd_principal * principal
    sobra = bobina - largura_ocupada

    folhas_por_passada = qtd_principal
    passadas = math.ceil(qtde_folhas / folhas_por_passada)

    peso_liquido_alternativo = (bobina * comprimento_bobina * gramatura_alternativa * passadas) / 10000000
    peso_bruto_alternativo = peso_liquido_alternativo * 1.022

    cortes = [
        ("REFORÇO G", 12, 24.5),
        ("REFORÇO GG", 31, 15.2),
        ("REFORÇO GARRAFA", 12.5, 7.5)
    ]

    # =========================
    # FUNÇÃO DE CÁLCULO
    # =========================

    def calcular_melhor_orientacao(larg_area, alt_area, larg_peca, alt_peca):
        qx1 = int(larg_area // larg_peca)
        qy1 = int(alt_area // alt_peca)
        total1 = qx1 * qy1

        qx2 = int(larg_area // alt_peca)
        qy2 = int(alt_area // larg_peca)
        total2 = qx2 * qy2

        if total2 > total1:
            return total2, alt_peca, larg_peca, qx2, qy2
        else:
            return total1, larg_peca, alt_peca, qx1, qy1

    # =========================
    # PROCESSAMENTO
    # =========================

    resultados = []

    for nome, larg, alt in cortes:
        total, l, a, qx, qy = calcular_melhor_orientacao(
            sobra, comprimento_bobina, larg, alt
        )

        resultados.append({
            "nome": nome,
            "total": total,
            "largura": l,
            "comprimento": a,
            "qx": qx,
            "qy": qy
        })

    # =========================
    # ÁREA
    # =========================

    area_total = bobina * comprimento_bobina
    area_principal = qtd_principal * principal * comprimento_bobina

    for r in resultados:
        area_pecas = r["total"] * (r["largura"] * r["comprimento"])
        r["area_total_aproveitada"] = area_principal + area_pecas
        r["perda"] = area_total - r["area_total_aproveitada"]
        r["perda_percentual"] = (r["perda"] / area_total) * 100

    # =========================
    # DECISÃO
    # =========================

    op1 = resultados[0]
    op2 = resultados[1]
    op3 = resultados[2]

    if op1["total"] == 0 and op2["total"] == 0:
        melhor_base = None
    elif op1["perda_percentual"] <= op2["perda_percentual"]:
        melhor_base = op1
    else:
        melhor_base = op2

    melhor_final = None

    if melhor_base is None:
        if op3["total"] > 0:
            melhor_final = op3
    else:
        diferenca = melhor_base["perda_percentual"] - op3["perda_percentual"]

        if op3["total"] > 0 and diferenca >= 5:
            melhor_final = op3
        else:
            melhor_final = melhor_base

    # =========================
    # GRÁFICO
    # =========================

    fig, ax = plt.subplots(figsize=(12, 6))

    # área principal
    for i in range(qtd_principal):
        x = i * principal
        ax.add_patch(plt.Rectangle(
            (x, 0),
            principal,
            comprimento_bobina,
            edgecolor='black',
            linewidth=0.5,
            facecolor=(0.38, 0.8, 0.96)
        ))

    # sobra
    ax.add_patch(plt.Rectangle(
        (largura_ocupada, 0),
        sobra,
        comprimento_bobina,
        edgecolor='black',
        linewidth=0.5,
        facecolor=(0.68, 0.68, 0.68)
    ))

    # desenhar peças
    if melhor_final and melhor_final["total"] > 0:
        total_comp = melhor_final["qy"] * melhor_final["comprimento"]
        folga_vertical = comprimento_bobina - total_comp
        offset_y = folga_vertical / 2

        x_base = largura_ocupada

        for i in range(melhor_final["qx"]):
            for j in range(melhor_final["qy"]):
                x = x_base + i * melhor_final["largura"]
                y = offset_y + j * melhor_final["comprimento"]

                ax.add_patch(plt.Rectangle(
                    (x, y),
                    melhor_final["largura"],
                    melhor_final["comprimento"],
                    edgecolor='black',
                    linewidth=0.5,
                    facecolor=(0.96, 0.78, 0.68)
                ))

    ax.set_xlim(0, bobina)
    ax.set_ylim(0, comprimento_bobina)
    ax.set_title("Melhor Aproveitamento")
    ax.axis('off')

    # =========================
    # RETORNO
    # =========================

    return {
        "melhor": melhor_final,
        "peso_liq_original": peso_liquido_original,
        "peso_bruto_original": peso_bruto_original,
        "peso_liq_alt": peso_liquido_alternativo,
        "peso_bruto_alt": peso_bruto_alternativo,
        "passadas": passadas,
        "figura": fig
    }