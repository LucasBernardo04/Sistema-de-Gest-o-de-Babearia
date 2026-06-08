fila = []
atendidos = []
faturamento = 0.0

print("=== BARBEARIA ===")

while True:
    print("\n1 - Adicionar cliente")
    print("2 - Atender proximo")
    print("3 - Ver fila")
    print("4 - Faturamento")
    print("0 - Sair")
    opcao = input("Opcao: ")

    if opcao == "1":
        nome = input("Nome do cliente: ")
        print("Servicos: 1-Corte(35) 2-Barba(25) 3-Corte+Barba(55) 4-Sobrancelha(15) 5-Hidratacao(30)")
        escolha = input("Digite os numeros separados por virgula: ")
        precos = {"1": ("Corte", 35), "2": ("Barba", 25), "3": ("Corte+Barba", 55), "4": ("Sobrancelha", 15), "5": ("Hidratacao", 30)}
        servicos = []
        total = 0
        for c in escolha.split(","):
            c = c.strip()
            if c in precos:
                servicos.append(precos[c])
                total += precos[c][1]
        if servicos:
            fila.append({"nome": nome, "servicos": servicos, "total": total})
            print("Cliente adicionado! Total: R$", total)
        else:
            print("Nenhum servico valido.")

    elif opcao == "2":
        if not fila:
            print("Fila vazia!")
        else:
            cliente = fila.pop(0)
            print("Atendendo:", cliente["nome"])
            for s, p in cliente["servicos"]:
                print(" -", s, "R$", p)
            print("Total: R$", cliente["total"])
            fim = input("Concluido? (s/n): ")
            if fim == "s":
                atendidos.append(cliente)
                faturamento += cliente["total"]
                print("Finalizado! Faturamento: R$", faturamento)
            else:
                fila.insert(0, cliente)
                print("Cliente voltou para a fila.")

    elif opcao == "3":
        if not fila:
            print("Fila vazia!")
        else:
            for i, c in enumerate(fila):
                print(i+1, "-", c["nome"], "| Total: R$", c["total"])

    elif opcao == "4":
        print("Atendidos:", len(atendidos))
        print("Na fila:", len(fila))
        print("Faturamento: R$", faturamento)

    elif opcao == "0":
        print("Atendidos:", len(atendidos))
        print("Faturamento total: R$", faturamento)
        print("Ate logo!")
        break