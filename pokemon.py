import requests
import random
import itertools

r = requests.get

url = "https://pokeapi.co/api/v2/pokemon/"
data = requests.get(url=url).json()


def main():
    p1_pokemon, p2_pokemon = get_pokemon()
    p1_stats = list_stats(p1_pokemon)
    p2_stats = list_stats(p2_pokemon)
    moves_p1 = get_moves(p1_pokemon)
    moves_p2 = get_moves(p2_pokemon)
    pokedex = {
        "Player One": {"name": p1_pokemon, "stats": p1_stats, "moves": moves_p1},
        "Player Two": {"name": p2_pokemon, "stats": p2_stats, "moves": moves_p2},
    }

    show_ui(pokedex, p1_pokemon)


def get_pokemon():
    ct = 1
    while True:
        try:
            name = input(f"Player {ct} Choose your Pokemon! ").capitalize().strip()
            pokemon = r(f"{url}{name}/").json()
            pokemon_1 = (pokemon["name"]).capitalize()
            ct += 1
            break
        except KeyError:
            print("Pokemon does not exist, pick again")
        except requests.RequestException:
            print("Unknown error, try again")
            continue

    while True:
        try:
            name = input(f"Player {ct} Choose your Pokemon! ").capitalize().strip()
            pokemon = r(f"{url}{name}/").json()
            pokemon_2 = (pokemon["name"]).capitalize()
            if pokemon_2 == pokemon_1:
                print("Pokemon already chosen")
                continue
            break
        except KeyError:
            print("Pokemon does not exist, pick again")
        except requests.RequestException:
            print("Unknown error, try again")
            continue

    return pokemon_1, pokemon_2


def list_stats(pokemon):
    list = {}
    data = r(f"{url}{pokemon}/").json()
    for x in data["stats"]:
        name = x["stat"]["name"]
        stat = x["base_stat"]
        list[name] = stat
    return list


def get_moves(pokemon):
    data = r(f"{url}{pokemon}/").json()
    list = random.sample(data["moves"], k=6)
    moves = []
    for x in list:
        move_url = x["move"]["url"]
        move_set = get_move_stat(move_url)
        moves.append(move_set)
    return moves


def get_move_stat(move_url):
    moves = r(f"{move_url}").json()
    move_set = dict(itertools.islice(moves.items(), 1, 7))
    return move_set


def show_ui(pokedex, player_pokemon):
    for x in pokedex["Player One"]["moves"]:
        Moves, Ap = x["name"].capitalize(), x["power"]
        return Moves, Ap


if __name__ == "__main__":
    main()
