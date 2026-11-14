from src.repository import OficinaRepository


def exibir_menu():
    print("\n" + "=" * 50)
    print("  SISTEMA DE CONTROLE DE FERRAMENTAS - PROJETO SAE")
    print("=" * 50)
    print("1. Listar inventario completo de ferramentas")
    print("2. Consultar ferramentas por local (Oficina / Caixas / Box)")
    print("3. Listar ferramentas danificadas")
    print("4. Movimentar ferramenta entre locais")
    print("5. Atualizar estado de conservacao (Padrao / Danificada)")
    print("6. Cadastrar nova ferramenta")
    print("7. Cadastrar novo local")
    print("8. Consultar historico de movimentacoes")
    print("0. Sair")
    print("=" * 50)


def imprimir_ferramentas(ferramentas):
    if not ferramentas:
        print("\nNenhuma ferramenta encontrada.")
        return
    print(f"\n{'ID':<4} | {'Ferramenta':<35} | {'Categoria':<20} | {'Estado':<11} | {'Local Atual'}")
    print("-" * 105)
    for f in ferramentas:
        print(f"{f[0]:<4} | {f[1]:<35} | {f[2]:<20} | {f[3]:<11} | {f[4]}")


def main():
    repo = OficinaRepository()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()

        try:
            if opcao == "1":
                imprimir_ferramentas(repo.listar_ferramentas())

            elif opcao == "2":
                locais = repo.listar_locais()
                print("\nLocais disponiveis:")
                for loc in locais:
                    print(f"  {loc[0]} - {loc[1]}")
                id_local = int(input("Digite o ID do local: "))
                imprimir_ferramentas(repo.listar_ferramentas(id_local=id_local))

            elif opcao == "3":
                imprimir_ferramentas(repo.listar_ferramentas(estado="Danificada"))

            elif opcao == "4":
                imprimir_ferramentas(repo.listar_ferramentas())
                id_ferramenta = int(input("\nID da ferramenta a movimentar: "))
                locais = repo.listar_locais()
                print("\nLocais de destino:")
                for loc in locais:
                    print(f"  {loc[0]} - {loc[1]}")
                id_destino = int(input("ID do local de destino: "))
                responsavel = input("Nome do responsavel pela movimentacao: ").strip()
                if not responsavel:
                    print("Nome do responsavel obrigatorio.")
                    continue
                repo.movimentar_ferramenta(id_ferramenta, id_destino, responsavel)
                print("Movimentacao registrada com sucesso!")

            elif opcao == "5":
                imprimir_ferramentas(repo.listar_ferramentas())
                id_ferramenta = int(input("\nID da ferramenta: "))
                print("Estados possiveis: 1 - Padrao | 2 - Danificada")
                escolha = input("Novo estado (1 ou 2): ").strip()
                novo_estado = "Padrao" if escolha == "1" else "Danificada" if escolha == "2" else None
                if not novo_estado:
                    print("Opcao invalida.")
                    continue
                if repo.atualizar_estado(id_ferramenta, novo_estado):
                    print(f"Estado atualizado para '{novo_estado}'.")
                else:
                    print("Ferramenta nao encontrada.")

            elif opcao == "6":
                nome = input("Nome da ferramenta: ").strip()
                categoria = input("Categoria (ex.: Medicao, Eletrica, Chaves): ").strip()
                locais = repo.listar_locais()
                print("\nLocais disponiveis:")
                for loc in locais:
                    print(f"  {loc[0]} - {loc[1]}")
                id_local = int(input("ID do local inicial: "))
                responsavel = input("Responsavel pelo cadastro: ").strip()
                novo_id = repo.cadastrar_ferramenta(nome, categoria, "Padrao", id_local, responsavel)
                print(f"Ferramenta cadastrada com sucesso! ID: {novo_id}")

            elif opcao == "7":
                nome_local = input("Nome do novo local: ").strip()
                novo_id = repo.criar_local(nome_local)
                print(f"Local cadastrado com sucesso! ID: {novo_id}")

            elif opcao == "8":
                filtro = input("Digite o ID da ferramenta (ou Enter para ver todo o historico): ").strip()
                id_f = int(filtro) if filtro else None
                historico = repo.listar_historico(id_f)
                if not historico:
                    print("\nNenhum registro de movimentacao encontrado.")
                else:
                    print(f"\n{'ID':<4} | {'Ferramenta':<28} | {'Origem':<25} | {'Destino':<25} | {'Data':<19} | {'Responsavel'}")
                    print("-" * 135)
                    for h in historico:
                        data_fmt = h[4].strftime("%d/%m/%Y %H:%M")
                        print(f"{h[0]:<4} | {h[1]:<28} | {h[2]:<25} | {h[3]:<25} | {data_fmt:<19} | {h[5]}")

            elif opcao == "0":
                print("Encerrando o sistema...")
                break

            else:
                print("Opcao invalida. Tente novamente.")

        except ValueError as e:
            print(f"Erro de entrada/validacao: {e}")
        except Exception as e:
            print(f"Erro inesperado: {e}")


if __name__ == "__main__":
    main()