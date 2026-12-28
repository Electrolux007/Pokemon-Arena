import requests

r = requests.get

url = "https://pokeapi.co/api/v2/pokemon/"
data = requests.get(url=url).json()


def main():
    p1_pokemon, p2_pokemon = get_pokemon()
    p1_stats, p2_stats = list_stats(p1_pokemon, p2_pokemon)
    pokedex = {
        "Player One": {p1_pokemon: p1_stats},
        "Player Two": {p2_pokemon: p2_stats},
    }
    print(pokedex)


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

    return (pokemon_1, pokemon_2)


def list_stats(pokemon_1, pokemon_2):
    list_1 = {}
    list_2 = {}
    data = r(f"{url}{pokemon_1}/").json()
    for x in data["stats"]:
        name = x["stat"]["name"]
        stat = x["base_stat"]
        list_1[name] = stat
    data = r(f"{url}{pokemon_2}/").json()
    for x in data["stats"]:
        name = x["stat"]["name"]
        stat = x["base_stat"]
        list_2[name] = stat
    return (list_1, list_2)


if __name__ == "__main__":
    main()
