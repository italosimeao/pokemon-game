import pickle

from pokemon import *
from pessoa import *


def escolher_pokemon_inicial(player):
    print("Olá {}, você poderá escolher agora o Pokémon que irá lhe acompanhar nessa jornada!".format(player))

    pikachu = PokemonEletrico("Pikachu", level=1)
    charmander = PokemonFogo("Charmander", level=1)
    squirtle = PokemonAgua("Squirtle", level=1)

    print("Você possui 3 escolhas:")
    print("1 -", pikachu)
    print("2 -", charmander)
    print("3 -", squirtle)

    while True:
        escolha = input("Escolha o seu Pokémon: ").strip()

        if escolha == "1":
            player.capturar(pikachu)
            break
        elif escolha == "2":
            player.capturar(charmander)
            break
        elif escolha == "3":
            player.capturar(squirtle)
            break
        else:
            print("Escolha inválida")

def salvar_jogo(player):
    try:
        with open("database.db", "wb") as arquivo:
            pickle.dump(player, arquivo)
            print("Jogo salvo com sucesso")
    except Exception as error:
        print("Erro ao salvar jogo")
        print(error)

def carregar_jogo():
    try:
        with open("database.db", "rb") as arquivo:
            player = pickle.load(arquivo)
            print("Loading feito com sucesso")
            return player
    except Exception as error:
        print("Save não encontrado")


if __name__ == "__main__":
    print('-----------------------------------------')
    print("Bem-vindo ao Game Pokemon RPG de terminal")
    print('-----------------------------------------')

    player = carregar_jogo()

    if not player:

        nome = input("Olá qual é o seu nome: ")
        player = Player(nome)

        print("Olá {}, Esse é o mundo habitado por pokemons,"
              " a partir de agora sua missão é se tornar um mestre dos pokemons!".format(player))
        print("Capture o máximo de pokemons que conseguir e lute com seus inimigos")

        # Correção: Mantida apenas uma chamada para evitar a exibição duplicada do saldo no console
        player.mostrar_dinheiro()

        # 2. Verifica a necessidade de escolher o Pokémon inicial
        if player.pokemons:
            print("Já vi que você tem alguns pokemons!")
        else:
            print("Você não tem nenhum pokemon, portanto precisa escolher um! ")
            escolher_pokemon_inicial(player)

        print("Pronto, agora que você já possui um pokemon, enfrente seu arqui-rival desde o jardim da infancia Gary!")
        # Correção: Simplificada a atribuição dupla redundante de variáveis
        gary = Inimigo("Gary", pokemons=[PokemonAgua("Squirtle", level=1)])
        player.batalhar(gary)

        # 3. Executa a primeira exploração imediata do mapa (onde o pokémon pode aparecer ou fugir)
        player.explorar()

        # 4. Exibe a listagem consolidada contendo todos os Pokémons do jogador até aqui
        player.mostrar_pokemons()

        salvar_jogo(player)

    # 5. Entra no loop contínuo do jogo
    while True:
        print("------------------------------")
        print("\nO que você deseja fazer?")
        print("1 - Explorar o mapa")
        print("2 - Lutar com um inimigo")
        print("3 - Ver meus Pokémons")
        print("0 - Sair do jogo")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            player.explorar()
            salvar_jogo(player)
        elif opcao == "2":
            inimigo1 = Inimigo("Gary", pokemons=[PokemonAgua("Squirtle", level=1)])
            player.batalhar(inimigo1)
            salvar_jogo(player)
        elif opcao == "3":
            player.mostrar_pokemons()
        elif opcao == "0":
            print("Saindo do jogo... Até a próxima jornada!")
            break
        else:
            print("Opção inválida!")
