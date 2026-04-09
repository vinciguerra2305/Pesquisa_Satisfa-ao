# Programa de Pesquisa de Atendimento ao Cliente

# Inicialização dos contadores
contador_excelente = 0
contador_bom = 0
contador_ruim = 0

# Loop para coletar dados dos 50 entrevistados
for i in range(1, 51):
    print(f"\n{'='*50}")
    print("PESQUISA DE SATISFAÇÃO")
    print(f"{'='*50}")
    
    # Coleta do nome
    nome = input("Por favor, digite seu nome: ")
    
    # Coleta da idade
    idade = int(input("Por favor, digite sua idade: "))
    
    # Coleta da opinião com validação
    while True:
        print("\nOpções de avaliação:")
        print("1: EXCELENTE")
        print("2: BOM")
        print("3: RUIM")
        opiniao = input("Digite a opinião (1, 2 ou 3): ")
        
        if opiniao in ['1', '2', '3']:
            break
        else:
            print("Opção inválida! Por favor, digite 1, 2 ou 3.")
    
    # Contabilização das respostas
    if opiniao == '1':
        contador_excelente += 1
        opiniao_texto = "EXCELENTE"
    elif opiniao == '2':
        contador_bom += 1
        opiniao_texto = "BOM"
    else:
        contador_ruim += 1
        opiniao_texto = "RUIM"
    
    # Exibe confirmação
    print(f"\n✓ Registro salvo: {nome}, {idade} anos - {opiniao_texto}")

# Exibição dos resultados finais
print(f"\n{'='*50}")
print("RESULTADO DA PESQUISA")
print(f"{'='*50}")
print(f"a) Quantidade de respostas 'EXCELENTE': {contador_excelente}")
print(f"b) Quantidade de respostas 'RUIM': {contador_ruim}")
print(f"{'='*50}")