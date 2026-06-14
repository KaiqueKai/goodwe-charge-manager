# ==========================================
# GOODWE CHARGE MANAGER
# Sprint 2 - Sistema Inteligente de Recarga
# ==========================================

LIMITE_POTENCIA = 60

sessoes = []


def calcular_tarifa(hora):
    if 0 <= hora <= 6:
        return 0.50
    elif 7 <= hora <= 17:
        return 0.80
    elif 18 <= hora <= 22:
        return 1.20
    else:
        return 0.80


def iniciar_sessao():

    veiculo = input("ID do veículo: ")

    try:
        potencia = float(input("Potência desejada (kW): "))
        energia = float(input("Energia consumida (kWh): "))
        hora = int(input("Hora atual (0-23): "))
    except ValueError:
        print("Entrada inválida!")
        return

    tarifa = calcular_tarifa(hora)

    sessao = {
        "veiculo": veiculo,
        "potencia": potencia,
        "energia": energia,
        "tarifa": tarifa,
        "status": "Carregando"
    }

    sessoes.append(sessao)

    print("\nSessão criada com sucesso!")

    controlar_demanda()


def controlar_demanda():

    potencia_total = 0

    for sessao in sessoes:
        if sessao["status"] == "Carregando":
            potencia_total += sessao["potencia"]

    print(f"\nPotência total atual: {potencia_total:.1f} kW")

    if potencia_total > LIMITE_POTENCIA:

        print("\nALERTA!")
        print("Limite de potência excedido!")
        print("Redistribuindo potência...\n")

        ativos = []

        for sessao in sessoes:
            if sessao["status"] == "Carregando":
                ativos.append(sessao)

        if len(ativos) > 0:

            nova_potencia = LIMITE_POTENCIA / len(ativos)

            for sessao in ativos:
                sessao["potencia"] = round(nova_potencia, 2)

            print("Potência redistribuída com sucesso!")


def encerrar_sessao():

    if len(sessoes) == 0:
        print("\nNenhuma sessão cadastrada.")
        return

    veiculo = input("ID do veículo: ")

    for sessao in sessoes:

        if sessao["veiculo"] == veiculo:

            sessao["status"] = "Finalizada"

            print("\nSessão encerrada.")
            return

    print("\nVeículo não encontrado.")


def visualizar_sessoes():

    if len(sessoes) == 0:
        print("\nNenhuma sessão cadastrada.")
        return

    print("\n===== SESSÕES =====")

    for sessao in sessoes:

        print(f"""
Veículo: {sessao['veiculo']}
Potência: {sessao['potencia']} kW
Energia: {sessao['energia']} kWh
Tarifa: R$ {sessao['tarifa']:.2f}/kWh
Status: {sessao['status']}
---------------------------
""")


def simular_ocpp():

    if len(sessoes) == 0:
        print("\nNenhuma sessão para enviar.")
        return

    print("\n===== SIMULAÇÃO OCPP =====")

    for sessao in sessoes:

        print("\nEnviando dados da sessão...")

        print(f"""
{{
    "veiculo": "{sessao['veiculo']}",
    "potencia": {sessao['potencia']},
    "status": "{sessao['status']}"
}}
""")

        print("Resposta recebida:")
        print('{"status": "Accepted"}')

    print("\nComunicação finalizada.")


def relatorio():

    if len(sessoes) == 0:
        print("\nNenhuma sessão cadastrada.")
        return

    energia_total = 0
    faturamento = 0

    for sessao in sessoes:

        energia_total += sessao["energia"]

        faturamento += (
            sessao["energia"] * sessao["tarifa"]
        )

    print("\n===== RELATÓRIO =====")

    print(f"Total de sessões: {len(sessoes)}")
    print(f"Energia fornecida: {energia_total:.2f} kWh")
    print(f"Faturamento estimado: R$ {faturamento:.2f}")


while True:

    print("""
=================================
GOODWE CHARGE MANAGER
=================================
1 - Iniciar sessão
2 - Encerrar sessão
3 - Visualizar sessões
4 - Simular comunicação OCPP
5 - Relatório
6 - Sair
=================================
""")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        iniciar_sessao()

    elif opcao == "2":
        encerrar_sessao()

    elif opcao == "3":
        visualizar_sessoes()

    elif opcao == "4":
        simular_ocpp()

    elif opcao == "5":
        relatorio()

    elif opcao == "6":
        print("\nEncerrando sistema...")
        break

    else:
        print("\nOpção inválida.")