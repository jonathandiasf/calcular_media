def cadastrar_notas():
    notas = []
    while True:
        try:
            nota = float(input("Digite a nota do aluno (ou -1 para terminar:"))
            if nota == -1:
                break
            elif 0 <= nota <= 10:
                notas.append(nota)
            else:
                print("Nota inválida!")
        except ValueError:
            print("Entrada inválida! Digite apeenas números.")
    return notas
    
def calcular_media(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

def verificar_situacao(media):
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"

def relatorio_final(notas):
    print("\n==== RELATÓRIO FINAL ====")
    print(f"Notas cadastradas: {notas}")
    media = calcular_media(notas)
    print(f"Média: {media:.2f}")
    situacao = verificar_situacao(media)
    print(f"Situação do aluno: {situacao}")
    print("=========================")

# Programa principal 
def main():
    print("=== Sistema de cadastro de notas ===")
    notas = cadastrar_notas()
    relatorio_final(notas)

# Executar o programa 
if __name__ == "__main__":
    main()

