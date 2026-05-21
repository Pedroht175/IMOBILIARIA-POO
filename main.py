from imovel import Imovel

print("===== SISTEMA DE ORÇAMENTO DE ALUGUEL - IMOBILIÁRIA R.M =====")

# 1. Entrada de dados
tipo = input("Digite o tipo do imóvel (Apartamento, Casa, Estudio): ").strip()
quartos = int(input("Quantidade de quartos: "))
vagas = int(input("Quantidade de vagas: "))
criancas = input("Possui crianças? (s/n): ").strip().lower()

possui_criancas = True
if criancas == "n":
    possui_criancas = False

# 2. Criando o objeto com a classe que está no outro arquivo
imovel = Imovel(tipo, quartos, vagas, possui_criancas)

# 3. Calculando os valores através das funções da classe
valor = imovel.calcular_aluguel()
contrato = imovel.calcular_contrato()
# 4. Mostrando o resultado na tela
print("\n===== ORÇAMENTO FINAL =====")
print(f"Valor mensal do aluguel: R$ {valor:.2f}")
print(f"Parcelas do contrato: 5x de R$ {contrato:.2f}")

# 5. Gerando o arquivo CSV automaticamente
imovel.gerar_csv()