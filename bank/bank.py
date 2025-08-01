# se a saudação começa com hello ($0), se começa com "h" ($20) e para as demais ($100)

# comando .startswith() verifica se a string inicia com o parametro passado retornando True ou False
# ex str.startswith("H") -> verifica se começa com H
# str.startswith(prefix[, start[, end]]) -> https://docs.python.org/3/library/stdtypes.html#str.startswith

interact = input("Greeting: ").strip().lower()

def interaction(interact):
    if interact.startswith("hello"):
        return "$0"
    elif interact.startswith("h"):
        return "$20"
    else:
        return "$100"

print(interaction(interact))
