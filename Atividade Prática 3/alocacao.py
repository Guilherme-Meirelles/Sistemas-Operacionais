import sys

def lerMem(caminhoArq):
    with open(caminhoArq,'r') as f:
        tamMemoria = int(f.readline())
        str_mem = f.readline()
        memoria = [int(char) for char in str_mem]
        
    return tamMemoria, memoria

def encontrarBlocosLivres(memoria):
    
    blocosLivres = []
    i = 0
    while i < len(memoria):
        if memoria[i] == 0:
            inicio = i
            while i < len(memoria) and memoria[i] == 0:
                i += 1
            blocosLivres.append((inicio, i - inicio)) #primeiro valor indice do bloco livre, segundo valor é tamanho do bloco livre
        else:
            i += 1
    return blocosLivres

def firstFit(blocoLivres, tamAlocacao):
    for inicio, tam in blocosLivres:
        if tam >= tamAlocacao:
            return inicio
    return None

def worstFit(blocoLivres, tamAlocacao):
    
    pior = None
    for inicio,tam in blocosLivres:
        if tam >= tamAlocacao:
            if pior is None or tam > pior[1]:
                pior = (inicio,tam)
    return pior[0] if pior != None else None

def bestFit(blocoLivres, tamAlocacao):
    
    melhor = None
    for inicio,tam in blocosLivres:
        if tam >= tamAlocacao:
            if melhor is None or tam < melhor[1]:
                melhor = (inicio,tam)
    return melhor[0] if melhor != None else None

def alocar(memoria, indiceInicioAloc, tamAlocacao, pid):
    
    for i in range(indiceInicioAloc, indiceInicioAloc + tamAlocacao):
        memoria[i] = pid
        

if __name__ == "__main__":
    estrategia = sys.argv[1]
    caminhoArq = sys.argv[2]
    tamanhoMem, memoria = lerMem(caminhoArq)
    print(f'Estado inicial da memória: {memoria}')
    print("---"*tamanhoMem)
    while True:
        
        tamAlocacao = int(input("Informe o tamanho de alocação: "))
        
        if tamAlocacao == -1:
            break
        blocosLivres = encontrarBlocosLivres(memoria)
        if not blocosLivres:
            print("Não há mais memória livre para alocar")
            break
        
        if estrategia == "first":
            indiceInicioAloc = firstFit(blocosLivres, tamAlocacao)
        elif estrategia == "best":
            indiceInicioAloc = bestFit(blocosLivres, tamAlocacao)
        elif estrategia == "worst":
            indiceInicioAloc = worstFit(blocosLivres, tamAlocacao)
            
        pid = max(memoria) + 1
        if (indiceInicioAloc != None):
            alocar(memoria,indiceInicioAloc, tamAlocacao, pid)
        else: 
            print("Não há espaço suficiente na memória para escrever este registro, insira outro")
        print("Estado atual da memoria: ")
        print(memoria)
        print("---"*tamanhoMem)
        
        
        
        
print("Alocações encerradas.\n")
print("Estado final da memória:")
print(memoria)