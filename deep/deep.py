# são aceitas apenas as respostas "42" e "forty two" ignorando case sensitive

answer = input("qual a resposta para a vida, o universo e tudo mais? ").strip().lower()

if answer in ["42", "forty two", "forty-two"]:
    print("Yes")
else:
    print("No")
