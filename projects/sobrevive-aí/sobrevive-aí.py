#inventário
agua=1
sopa=2
arma=0
armafogo=0
bandaid=0

#status
vida=100
ferida=0
sede=10
fome=10

#tempo
noite=1
hora=23
minuto=37

#menu yipee
print("=============================")
print("=      sobrevive aí :D      =")
print("=============================")

print("você mora sozinho num apartamento e foi pegar uma sopa")
print("tá bem tarde")
print("você ouve uns barulhos estranhos, parece que tem algo lá fora...:(")

#lugares
def cozinha():
    print("\nvocê está na cozinha")
    print("\no que você vai fazer?")
    print("\n1. ouvir rádio")
    print("2. pegar uma sopa")
    print("3. olhar seu inventário")
    print("4. ver como você está")
    print("5. ir para o quarto")
    print("6. sair do jogo")
    return "cozinha"

def quarto():
    print("você está no quarto")
    return "quarto"

def banheiro():
    print("você está no banheiro")
    return "banheiro"

lugar="cozinha"

while True:
    armareal = "uma" if arma == 4 else "nenhuma"
    armafogoreal = "uma" if armafogo == 4 else "nenhuma"

    if lugar== "cozinha":

        lugar=cozinha()

        escolha = input("\n> ")

    if escolha== "1":
        print("o rádio tá com estática nessa estação, quer colocar outra?")
        opçãodoradio= input("(sim/não)\n> ")

    elif escolha== "2":
        sopa+=1
        print("você pegou uma sopa :D")

    elif escolha== "3":
        print(f"você tem:\n {agua} águas, {sopa} sopas, {bandaid} curativos, {armareal} faca e {armafogoreal} arma de fogo")

    elif escolha== "4":
        print(f"você tem {vida} de vida, {ferida} feridas, {sede} de sede e {fome} de fome")
    
    elif escolha== "5":
        print("você vai para o quarto...")
        
