import db


# ============================================
# Exibir tarefas no formato bonito
# ============================================
def mostrar_tarefas(lista):
    if not lista:
        print("\nNenhuma tarefa encontrada.\n")
        return

    for t in lista:
        status = "✔ Concluída" if t[4] == 1 else "❌ Pendente"
        print(f"""
ID: {t[0]}
Título: {t[1]}
Descrição: {t[2]}
Prioridade: {t[3]}
Status: {status}
Criada em: {t[5]}
---------------------------------------
""")


def menu():
    db.criar_banco()

    while True:
        print("""
====== GERENCIADOR DE TAREFAS ======
1 - Adicionar tarefa
2 - Listar tarefas
3 - Marcar como concluída
4 - Excluir tarefa
0 - Sair
""")
        opc = input("Escolha: ")

        if opc == "1":
            titulo = input("Título: ")
            descricao = input("Descrição: ")
            prioridade = input("Prioridade (baixa/média/alta): ")
            db.inserir_tarefa(titulo, descricao, prioridade)
            print("\n✔ Tarefa adicionada!\n")

        elif opc == "2":
            print("""
Filtros:
1 - Todas
2 - Por prioridade
3 - Por status (concluída/pendente)
""")
            filtro = input("Escolha: ")

            if filtro == "1":
                mostrar_tarefas(db.listar_todas())

            elif filtro == "2":
                prio = input("Prioridade (baixa/média/alta): ")
                mostrar_tarefas(db.listar_por_prioridade(prio))

            elif filtro == "3":
                st = input("Status (0 = pendente / 1 = concluída): ")
                mostrar_tarefas(db.listar_por_status(st))

        elif opc == "3":
            mostrar_tarefas(db.listar_todas())
            tid = input("ID da tarefa: ")
            db.concluir_tarefa(tid)
            print("\n✔ Tarefa concluída!\n")

        elif opc == "4":
            mostrar_tarefas(db.listar_todas())
            tid = input("ID da tarefa a excluir: ")
            db.excluir_tarefa(tid)
            print("\n🗑 Tarefa excluída!\n")

        elif opc == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!\n")


if __name__ == "__main__":
    menu()