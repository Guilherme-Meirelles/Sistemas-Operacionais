import string

totalSimbolos = 26

def carregaTabelaFrequencia(caminho):
    ranking = []
    with open(caminho, "r") as f:
        for linha in f:
            ranking.append(linha.strip())
    return ranking

def carregaCifraouGabarito(caminho, flagLinha):
    result = []
    with open(caminho, 'r') as f:
        for linha in f:
            result.append(linha.strip())
        if flagLinha:
            return result
        else:
            return ["".join(result)]


def calculaFrequencia(msg):
    
    contagem = {letra: 0 for letra in string.ascii_uppercase}
   
    for char in msg:
        contagem[char] += 1

    ranking = sorted(contagem.items(), key=lambda item: item[1], reverse=True)

    return ranking

def calcDesloc(charFreqCifra, charFreqIdioma):
    
    posCifra = ord(charFreqCifra) - ord('A')
    posIdioma = ord(charFreqIdioma) - ord('A')
    
    deslocD = (posIdioma - posCifra) % totalSimbolos
    deslocE = (posCifra - posIdioma) % totalSimbolos
    
    return deslocD, deslocE

def shift(char, deslocamento):
    
    posPartida = ord(char) - ord('A')
    posFim = (posPartida + deslocamento) % totalSimbolos
    return chr(posFim + ord('A'))
    
      
rankingFreqIdioma= carregaTabelaFrequencia("ranking_freq_PTBR.txt")
cifras = carregaCifraouGabarito("ranking_freq_PTBR.txt",1)
gabarito = carregaCifraouGabarito("gabarito.txt",1)


for i in range(len(cifras)):
    rankingFreqCifra = calculaFrequencia(cifras[i])
    charFreqCifra = rankingFreqCifra[0][0]

for i in range(len(rankingFreqIdioma)):
    charFreqIdioma = rankingFreqIdioma[i]
    desloqD, deslocE = calcDesloc(charFreqCifra, charFreqIdioma)
    
    for j in range(len(rankingFreqIdioma)):
        
        charFreqIdioma = rankingFreqIdioma[j]
        desloqD, deslocE = calcDesloc(charFreqCifra, charFreqIdioma)
        
        primeiroCharCifra = cifras[i][0]
        primeiroCharGabarito = cifras[i][0]
        
        if shift(primeiroCharCifra, desloqD) == primeiroCharGabarito:
            print(f"Chave descoberta em {j+1} tentativas!")
            print(f"Deslocamento de {deslocE} para a esquerda. \n")
            break
        
        
        
