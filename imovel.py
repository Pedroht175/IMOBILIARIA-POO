import csv

class Imovel:
    def __init__(self, tipo, quartos=1, vagas=0, possesses_criancas=True):
        self.tipo = tipo.lower()
        self.quartos = quartos
        self.vagas = vagas
        self.possui_criancas = possesses_criancas
        self.valor_aluguel = 0

    def calcular_aluguel(self):
        if self.tipo == "apartamento":
            self.valor_aluguel = 700
            if self.quartos == 2:
                self.valor_aluguel += 200
            if self.vagas > 0:
                self.valor_aluguel += 300
            if not self.possui_criancas:
                desconto = self.valor_aluguel * 0.05
                self.valor_aluguel -= desconto

        elif self.tipo == "casa":
            self.valor_aluguel = 900
            if self.quartos == 2:
                self.valor_aluguel += 250
            if self.vagas > 0:
                self.valor_aluguel += 300

        elif self.tipo == "estudio":
            self.valor_aluguel = 1200
            if self.vagas >= 2:
                self.valor_aluguel += 250
            if self.vagas > 2:
                vagas_extras = self.vagas - 2
                self.valor_aluguel += (vagas_extras * 60)

        return self.valor_aluguel

    def calcular_contrato(self):
        return self.valor_aluguel / 5

    def gerar_csv(self):
        nome_arquivo = f"orcamento_{self.tipo}.csv"
        parcela = self.calcular_contrato()
        
        with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(['Parcela', 'Valor (R$)'])
            for i in range(1, 6):
                escritor.writerow([f'{i}ª Parcela', f'{parcela:.2f}'])
        
        print(f"\n[Sucesso] Arquivo '{nome_arquivo}' gerado com as parcelas!")