# 1) (0,5 p) Crie variáveis para armazenar seu nome, nota da prova escrita, série e turma. Após isso, mostre no terminal uma mensagem personalizada se apresentando.

# 2) (0,5 p) Crie uma lista com 3 atividades que você gosta de fazer no final de semana.

# 3) (1,0 p) Crie uma condição que verifica se sua nota da prova é maior que a média 1,8.

# 4) (1,0 p) Crie uma função mostra no terminal a quantidade de litros de água que devem ser consumidos diariamente por uma pessoa. Depois execute a função colocando um peso como parâmetro.
# Para calcular, siga a fórmula: qtd_litros = 0,035 * peso.

# 5) (1,0 p) Crie um código que verifica se "estudar" existe na lista criada da questão 2. Use o laço de repetição que preferir.

# 6) (1,0 p) Crie um laço de repetição que conta de 1 a 128, mas ao invés de somar 1 no contador, multiplique-o por 2.

nome =  "arthur"
nota_ava = 3.0
serie = 3
turma = "DS-C"
print (f"Ola meu nome é {nome}, estou atualmente na serie {serie}{turma}, minha nota foi {nota_ava}.")

atividades = ["Jogar","Tocar violão","Jogar Tenis de mesa"]

nota_boa = 1.8
if nota_ava >= nota_boa:
    print ("parabens Voce esta na media!!!")
else:
    print("sua nota não esta na media!!!")


peso = 70
def beberAgua():
    qtd_litros = peso*0.035
    print (f'Voce tem que beber {qtd_litros} litros.')
beberAgua()

for atividade in atividades :
    if atividade == "estudar":
        print ("Existe estudar na lista")
    else:
        print("Não tem a Palavra estudar na lista")



contador = 1
while contador <= 128:
    print (contador)
    contador = contador * 2

    


    
