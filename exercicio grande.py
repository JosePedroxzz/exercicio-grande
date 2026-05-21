alunos = []  # Cria uma lista vazia para armazenar os dados de todos os alunos

def classificar_aluno(nota):  # Define a função que classifica o aluno pela nota
    if nota >= 7:  # Verifica se a nota é maior ou igual a 7
        return "Aprovado"  # Retorna "Aprovado" se a condição for verdadeira
    elif nota >= 5:  # Verifica se a nota é maior ou igual a 5 (e menor que 7)
        return "Recuperação"  # Retorna "Recuperação" se a condição for verdadeira
    else:  # Caso nenhuma condição anterior seja verdadeira (nota menor que 5)
        return "Reprovado"  # Retorna "Reprovado"

def calcular_media(lista):  # Define a função que calcula a média das notas da turma
    if not lista:  # Verifica se a lista está vazia
        return 0  # Retorna 0 se não houver alunos cadastrados
    total = sum(a["nota"] for a in lista)  # Soma todas as notas dos alunos da lista
    return total / len(lista)  # Divide o total pelo número de alunos e retorna a média

def cadastrar_aluno():  # Define a função responsável por cadastrar um novo aluno
    print("\n--- Cadastro de Aluno ---")  # Exibe o título da seção de cadastro

    while True:  # Laço infinito para validar o nome
        try:  # Tenta executar o bloco abaixo
            nome = input("Nome do aluno: ").strip()  # Solicita o nome e remove espaços extras
            int(nome)  # Tenta converter o nome para inteiro
            print("Erro: nome inválido. Digite novamente.")  # Se converteu, é número, exibe erro
        except ValueError:  # Se não conseguiu converter, significa que é texto (nome válido)
            if nome:  # Verifica se o nome não está vazio
                break  # Sai do laço while
            else:  # Se estiver vazio
                print("Erro: o nome não pode ser vazio. Digite novamente.")  # Informa o erro

    while True:  # Laço infinito para validar a idade
        try:  # Tenta executar o bloco abaixo
            idade = int(input("Idade do aluno: "))  # Solicita a idade e converte para inteiro
            if idade <= 0:  # Verifica se a idade é inválida (zero ou negativa)
                print("Erro: a idade deve ser maior que 0. Digite novamente.")  # Informa o erro
            else:  # Se a idade for válida
                break  # Sai do laço while
        except ValueError:  # Captura erro caso o valor digitado não seja numérico
            print("Erro: valor não numérico. Digite uma idade válida.")  # Informa o erro

    while True:  # Laço infinito para validar a nota
        try:  # Tenta executar o bloco abaixo
            nota = float(input("Nota do aluno (0 a 10): ").replace(",", "."))  # Solicita a nota, troca vírgula por ponto e converte para decimal
            if nota < 0 or nota > 10:  # Verifica se a nota está fora do intervalo permitido
                print("Erro: a nota deve estar entre 0 e 10. Digite novamente.")  # Informa o erro
            else:  # Se a nota for válida
                break  # Sai do laço while
        except ValueError:  # Captura erro caso o valor digitado não seja numérico
            print("Erro: valor não numérico. Digite uma nota válida.")  # Informa o erro

    situacao = classificar_aluno(nota)  # Chama a função e armazena a situação do aluno

    aluno = {  # Cria um dicionário com os dados do aluno
        "nome": nome,        # Chave "nome" recebe o nome digitado
        "idade": idade,      # Chave "idade" recebe a idade digitada
        "nota": nota,        # Chave "nota" recebe a nota digitada
        "situacao": situacao # Chave "situacao" recebe a classificação calculada
    }

    alunos.append(aluno)  # Adiciona o dicionário do aluno à lista de alunos
    print(f"Aluno '{nome}' cadastrado com sucesso! Situação: {situacao}")  # Confirma o cadastro

def mostrar_resultados():  # Define a função que exibe o relatório final da turma
    print("\n" + "="*50)  # Imprime uma linha separadora
    print("       RELATÓRIO FINAL DA TURMA")  # Imprime o título do relatório
    print("="*50)  # Imprime outra linha separadora

    print("\n--- Lista de Alunos ---")  # Exibe o subtítulo da lista
    for i, aluno in enumerate(alunos, 1):  # Percorre a lista de alunos com índice começando em 1
        print(f"{i}. Nome: {aluno['nome']} | Idade: {aluno['idade']} | "
              f"Nota: {aluno['nota']:.1f} | Situação: {aluno['situacao']}")  # Exibe os dados de cada aluno

    media = calcular_media(alunos)  # Chama a função e armazena a média da turma
    aprovados   = sum(1 for a in alunos if a["situacao"] == "Aprovado")     # Conta quantos alunos foram aprovados
    recuperacao = sum(1 for a in alunos if a["situacao"] == "Recuperação")  # Conta quantos ficaram em recuperação
    reprovados  = sum(1 for a in alunos if a["situacao"] == "Reprovado")    # Conta quantos foram reprovados

    print(f"\n--- Estatísticas da Turma ---")  # Exibe o subtítulo das estatísticas
    print(f"Média da turma:            {media:.1f}")       # Exibe a média com 2 casas decimais
    print(f"Quantidade de aprovados:   {aprovados}")       # Exibe o total de aprovados
    print(f"Quantidade em recuperação: {recuperacao}")     # Exibe o total em recuperação
    print(f"Quantidade de reprovados:  {reprovados}")      # Exibe o total de reprovados

    maior_nota = max(aluno["nota"] for aluno in alunos)  # Encontra o valor da maior nota
    menor_nota = min(aluno["nota"] for aluno in alunos)  # Encontra o valor da menor nota

    for aluno in alunos:  # Percorre a lista para achar o aluno com a maior nota
        if aluno["nota"] == maior_nota:  # Verifica se a nota do aluno é igual à maior nota
            print(f"Aluno com maior nota: {aluno['nome']} ({aluno['nota']:.1f})")  # Exibe o aluno
            break  # Para o laço após encontrar o primeiro
    for aluno in alunos:  # Percorre a lista para achar o aluno com a menor nota
        if aluno["nota"] == menor_nota:  # Verifica se a nota do aluno é igual à menor nota
            print(f"Aluno com menor nota: {aluno['nome']} ({aluno['nota']:.1f})")  # Exibe o aluno
            break  # Para o laço após encontrar o primeiro

    print("="*50)  # Imprime linha separadora final

# --- Programa principal ---
print("="*50)  # Imprime linha separadora inicial
print("   SISTEMA DE CADASTRO DE ALUNOS")  # Exibe o título do sistema
print("="*50)  # Imprime outra linha separadora

continuar = True  # Define variável de controle do laço principal como verdadeira
while continuar:  # Repete enquanto o usuário quiser cadastrar alunos
    cadastrar_aluno()  # Chama a função de cadastro de aluno

    while True:  # Laço para validar a resposta do usuário
        resposta = input("\nDeseja cadastrar outro aluno? (s/n): ").strip().lower()  # Solicita resposta e padroniza em minúsculo
        if resposta in ("s", "n"):  # Verifica se a resposta é válida
            break  # Sai do laço se a resposta for válida
        print("Digite 's' para sim ou 'n' para não.")  # Informa que a resposta é inválida

    if resposta == "n":  # Verifica se o usuário não quer cadastrar mais alunos
        continuar = False  # Altera a variável de controle para encerrar o laço principal

if alunos:  # Verifica se há pelo menos um aluno cadastrado
    mostrar_resultados()  # Chama a função que exibe o relatório final
else:  # Caso nenhum aluno tenha sido cadastrado
    print("Nenhum aluno cadastrado.")  # Informa que não há dados para exibir