def criarDicionario(dicionario:dict):
    print("CRIANDO O DICIONARIO\n------------")
    print("Digite ponto (.) para finalizar..")
    while True:
        digitoCampo= input("campo: ")
        if digitoCampo==".":
            break
        else:
            print("1 -> str()\n 2 -> int()\n 3 -> float()\n 4 -> bool()")
            escolha=input("Escolha do tipo: ")
            match escolha:
                case'1':
                    dicionario[digitoCampo]=str
                case '2':
                    dicionario[digitoCampo]=int
                case '3':
                    dicionario[digitoCampo]=float
                case '4':
                    dicionario[digitoCampo]=bool

def adicionar(n=list)->None:
      n.append(listaDicionario.copy())  


def exibirNovo(dicionario:list):
    print("ESTRUTURA\n---------")
    for estrutura in dicionario:
        for v, t in estrutura.items():
            print(f"Campo: {v} : -> {(t)}") 
    print()

def Valor(d:dict)-> None:
    print("PREENCHENDO OS REGISTROS:\n-----------------")
    for v in d:
        d[v]= input(f"{type(v)} |{v} -> ")
    print()

def exibe(resultado:list)-> None:
    for i in resultado:
       print("REGISTROS") 
       for k,v in i:
           print(f"Campo: {k} -> valor: {v}")
    print()

def exibiTudo(tudo: list)-> None:
    print("EXIBINDO A TABELA\n---------------")
    for estrutura in tudo:
        print(f"REGISTROS") 
        print()
        for k,v in estrutura.items():
            print(f"{k}........:{v}")
        print()
        #for v in tudo:
        #print(f" valor: {v}")

import os 
os.system("clear")
listaDicionario={}
listaNova=[]
criarDicionario(listaDicionario)
adicionar(listaNova)
exibirNovo(listaNova)

Valor(listaDicionario)
adicionar(listaNova)
Valor(listaDicionario)
adicionar(listaNova)

exibiTudo(listaNova)


