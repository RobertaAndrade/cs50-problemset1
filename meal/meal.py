# pergunta ao user o horário e informa se é hora de algum lanchinho
# input deve seguir --- x:xx ou xx:xx
# 7-8h: breakfast | 12-13: lunch | 18-19: dinner
# hours, minutes = time.split(":")

def main():
    time = input("What time is it? ") # recebe o horário em string
    convertidinho = convert(time) # aplica o input (horário) no cálculo (convert) e converte para float

    if 7 <= convertidinho <= 8:
        print("breakfast time")
    elif 12 <= convertidinho <= 13:
        print("lunch time")
    elif 18 <= convertidinho <= 19:
        print("dinner time")

def convert(time):
    hours, minutes = time.split(":") # separa horário x:xx em x horas e x minutos
    return int(hours) + int(minutes)/60 # converte minutos para fração

if __name__ == "__main__":
    main()

# só roda o main() se o arquivo for rodado diretamente no programa principal, não importado
