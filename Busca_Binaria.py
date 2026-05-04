def busca_binaria(lista, alvo):
    inicio = 0
    fim = len(lista) - 1
    
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            return True
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return False

def resolver():               
    # Construindo as posições acumuladas (Soma de Prefixos)
    posicoes = [0] * (n + 1)
    for i in range(n):
        posicoes[i+1] = posicoes[i] + arcos[i]
    
    total = posicoes[n]
    # Usamos apenas as posições dos pontos (de 0 a n-1)
    pontos = posicoes[:-1]
    
    # Verificação geométrica: S deve ser divisível por 3
    if total % 3 != 0:
        return 0
    
    lado = total // 3
    contagem_triangulos = 0
    
    # Para cada ponto, buscamos se existem os outros dois vértices
    for i in range(n):
        p1 = pontos[i]
        
        # Se o primeiro ponto já passou de 1/3, não há novos triângulos
        if p1 >= lado:
            break
        
        # Buscamos manualmente p2 e p3
        if busca_binaria(pontos, p1 + lado):
            if busca_binaria(pontos, p1 + 2 * lado):
                contagem_triangulos += 1
    
    return contagem_triangulos
            
            
while True:
    try:
        # Lendo N
        n = int(input())
        
        # Lendo os comprimentos dos arcos
        arcos = list(map(int, input().split()))            
        
        print(resolver())
        
    except EOFError:
        break