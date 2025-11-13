import json
import os

ARQUIVO = "funcionarios.txt"

# =========================
# Funções de arquivo
# =========================
def carregar_dados():
    """Carrega dados do arquivo JSON."""
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_dados(funcionarios):
    """Salva lista de funcionários no arquivo."""
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(funcionarios, f, indent=4, ensure_ascii=False)

# =========================
# Funções principais
# =========================
def cadastrar_funcionario(funcionarios):
    print("\n--- Cadastro de Funcionário ---")
    nome = input("Nome: ")
    email = input("E-mail: ")
    endereco = input("Endereço: ")
    cargo = input("Cargo: ")
    salario_base = float(input("Salário Base (R$): "))
    dias_trabalhados = int(input("Dias Trabalhados: "))
    desconto = float(input("Desconto (R$): "))
    folga = input("Dia de Folga: ")

    salario_a_receber = (salario_base / 30) * dias_trabalhados
    valor_final = salario_a_receber - desconto

    funcionario = {
        "Nome": nome,
        "E-mail": email,
        "Endereço": endereco,
        "Cargo": cargo,
        "Salário Base": salario_base,
        "Dias Trabalhados": dias_trabalhados,
        "Desconto": desconto,
        "Salário a Receber": round(salario_a_receber, 2),
        "Valor Final": round(valor_final, 2),
        "Folga": folga
    }

    funcionarios.append(funcionario)
    salvar_dados(funcionarios)
    print("✅ Funcionário cadastrado com sucesso!")

def listar_funcionarios(funcionarios):
    print("\n--- Lista de Funcionários ---")
    if not funcionarios:
        print("Nenhum funcionário cadastrado.")
        return
    for i, f in enumerate(funcionarios, 1):
        print(f"{i}. {f['Nome']} - {f['Cargo']} | R${f['Valor Final']:.2f} | Folga: {f['Folga']}")

def consultar_salario_folga(funcionarios):
    nome = input("\nDigite o nome do funcionário: ").strip().lower()
    for f in funcionarios:
        if f["Nome"].strip().lower() == nome:
            print(f"\n📋 Funcionário: {f['Nome']}")
            print(f"Cargo: {f['Cargo']}")
            print(f"Salário Base: R${f['Salário Base']:.2f}")
            print(f"Dias Trabalhados: {f['Dias Trabalhados']}")
            print(f"Salário a Receber: R${f['Salário a Receber']:.2f}")
            print(f"Desconto: R${f['Desconto']:.2f}")
            print(f"Valor Final: R${f['Valor Final']:.2f}")
            print(f"Folga: {f['Folga']}")
            return
    print("❌ Funcionário não encontrado.")

def editar_funcionario(funcionarios):
    listar_funcionarios(funcionarios)
    if not funcionarios:
        return
    try:
        idx = int(input("\nNúmero do funcionário para editar: ")) - 1
        if idx < 0 or idx >= len(funcionarios):
            print("Número inválido.")
            return

        f = funcionarios[idx]
        print(f"\nEditando: {f['Nome']}")
        f["Nome"] = input(f"Nome ({f['Nome']}): ") or f["Nome"]
        f["E-mail"] = input(f"E-mail ({f['E-mail']}): ") or f["E-mail"]
        f["Endereço"] = input(f"Endereço ({f['Endereço']}): ") or f["Endereço"]
        f["Cargo"] = input(f"Cargo ({f['Cargo']}): ") or f["Cargo"]
        f["Salário Base"] = float(input(f"Salário Base ({f['Salário Base']}): ") or f["Salário Base"])
        f["Dias Trabalhados"] = int(input(f"Dias Trabalhados ({f['Dias Trabalhados']}): ") or f["Dias Trabalhados"])
        f["Desconto"] = float(input(f"Desconto ({f['Desconto']}): ") or f["Desconto"])
        f["Folga"] = input(f"Folga ({f['Folga']}): ") or f["Folga"]

        f["Salário a Receber"] = round((f["Salário Base"] / 30) * f["Dias Trabalhados"], 2)
        f["Valor Final"] = round(f["Salário a Receber"] - f["Desconto"], 2)

        salvar_dados(funcionarios)
        print("✅ Dados atualizados com sucesso!")
    except ValueError:
        print("Entrada inválida.")

def excluir_funcionario(funcionarios):
    listar_funcionarios(funcionarios)
    if not funcionarios:
        return
    try:
        idx = int(input("\nNúmero do funcionário para excluir: ")) - 1
        if idx < 0 or idx >= len(funcionarios):
            print("Número inválido.")
            return
        nome = funcionarios[idx]["Nome"]
        del funcionarios[idx]
        salvar_dados(funcionarios)
        print(f"🗑️ Funcionário '{nome}' excluído com sucesso!")
    except ValueError:
        print("Entrada inválida.")

# =========================
# Menu principal
# =========================
def menu():
    funcionarios = carregar_dados()
    while True:
        print("\n=== Sistema de Folha de Pagamento ===")
        print("1. Cadastrar Funcionário")
        print("2. Listar Funcionários")
        print("3. Consultar Salário e Folga")
        print("4. Editar Funcionário")
        print("5. Excluir Funcionário")
        print("6. Sair")

        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_funcionario(funcionarios)
        elif opcao == "2":
            listar_funcionarios(funcionarios)
        elif opcao == "3":
            consultar_salario_folga(funcionarios)
        elif opcao == "4":
            editar_funcionario(funcionarios)
        elif opcao == "5":
            excluir_funcionario(funcionarios)
        elif opcao == "6":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida.")

# =========================
# Execução
# =========================
if __name__ == "__main__":
    menu()
