import emoji
import random
import time


def defineEmoji(emojiName):
    return emoji.emojize(emojiName, language='pt')


emojiList = [defineEmoji(":pedra:"), defineEmoji(":jornal:"), defineEmoji(":tesoura:")]


def menuEscolha():
    print(f"""
    Digite o número da opção:

    [1] - Pedra {emojiList[0]} 
    [2] - Papel {emojiList[1]} 
    [3] - Tesoura {emojiList[2]} 

    """)


def escolhaAdversario():
    return emojiList[random.randint(0, 2)]


def escolhaPlayer(index):
    try:
        return emojiList[index - 1]
    except:
        print(f"\033[1;31;40mPor favor! Digite um número inteiro!\033[m")


def playerVenceu(player, adversario):
    if (((player == emojiList[0]) and (adversario == emojiList[2])) or
            (((player == emojiList[1]) and (adversario == emojiList[0])) or
             ((player == emojiList[2]) and (adversario == emojiList[1])))):
        return True;
    else:
        return False;


def adversarioVenceu(player, adversario):
    if (((player == emojiList[0]) and (adversario == emojiList[1])) or
            (((player == emojiList[1]) and (adversario == emojiList[2])) or
             ((player == emojiList[2]) and (adversario == emojiList[0])))):
        return True;
    else:
        return False;


def animacao_joKenPo():
    print("\nPrepare-se...", end="", flush=True)
    time.sleep(0.5)

    palavras = ["Jo", "Ken", "Po!"]

    print("\r", end="")  # Volta o cursor para o início da linha

    for palavra in palavras:
        # Imprime a palavra com um efeito de suspense
        print(f"{palavra} ", end="", flush=True)
        time.sleep(0.6)  # Pausa de 0.6 segundos entre cada palavra

    print("\n" + "=" * 20 + "\n")


def resultado(player, adversario):
    animacao_joKenPo()

    print(f"Resultado: {player} x {adversario}\n")

    if playerVenceu(player, adversario):
        print(f"\033[1;32;40mParabéns! Você venceu!\033[m")
    elif adversarioVenceu(player, adversario):
        print(f"\033[1;31;40mQue pena! Você perdeu!\033[m")
    else:
        print("\033[1;33;40mEmpate!\033[m")


def jogar():
    criarTitulo("JOKENPO")

    while True:
        menuEscolha()

        try:
            escolha = int(input("Digite o número da sua escolha: "))

            if escolha > 0 and escolha <= len(emojiList):
                resultado(escolhaPlayer(escolha), escolhaAdversario())
                break
        except:
            print("\033[1;31;40mPor favor! Digite apenas números inteiro!\033[m")


def criarTitulo(title):
    texto = f"  {emojiList[0]}  {title} {emojiList[2]}  "
    largura = 40
    print("\033[1;33m" + "┏" + "━" * (largura - 2) + "┓")
    print("┃" + texto.center(largura - 2) + "┃")
    print("┗" + "━" * (largura - 2) + "┛\033[m")


jogar()