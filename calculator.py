print("Bem vindos a calculadora. Meu nome é Louise e vou te ajudar a fazer algumas operações matemáticas.")
x = float(input("Digite o primeiro número que deseja calcular, desde que o mesmo" \
" pertenca ao conjunto dos números reais: "))
y = float(input("Digite o segundo número que deseja calcular, desde que o mesmo" \
" pertenca ao conjunto dos números reais: "))

print("Agora, escolha a operação que deseja realizar: ")
print("1 - Adição\n2 - Subtração\n3 - Multiplicação\n4 - Divisão")
operacao = input("Digite o número correspondente a operação desejada: ")

if operacao == "1":
    z = x + y
    print("A soma teve resultado de: ", z)

elif operacao == "2":
    z = x - y 
    print("A subtração teve resultado de: ", z)

elif operacao == "3":
    z = x * y
    print("A multiplicação teve resultado de: ", z)

elif operacao == "4":
    z = x / y
    print("A divisão teve resultado de: ", z)
