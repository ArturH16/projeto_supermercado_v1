import pymysql,time


def menu():
    time.sleep(2)
    print("""
          ESCOLHA UMA OPCÃO:

                        1 - ADICIONAR PRODUTO
                        2 - ATUALIZAR ESTOQUE DO PRODUTO
                        3 - CONSULTAR PRODUTOS CADASTRADOS
                        4 - REMOVER PRODUTO
                        5 - ATUALIZAR PREÇO DO PRODUTO
                        6 - SAIR
          """)
def msg_inicial(msg='BEM VINDO AO PROGRAMA'):
    tam = len(msg) - 6
    print('\033[32m','='* tam,msg,'='* tam,'\033[m')


def msg_final():
    print('FIM DO PROGRAMA')


def verifica_inteiro(msg='Digite um número inteiro: '):
    while True:
        try:
            num = int(input(msg))
        except (ValueError,TypeError):
            print('\033[31mPOR FAVOR, DIGITE UM NÚMERO INTEIRO VÁLIDO\033[m')
            continue
        else:
            break
    return num


def verifica_real(msg='Digite um número real: '):
    while True:
        try:
            num = float(input(msg))
        except ValueError:
            print('\033[31mPOR FAVOR, DIGITE UM NÚMERO REAL VÁLIDO\033[m')
            continue
        else:
            break
    return num


def verifica_entrada_str(msg):
    while True:
        entrada = input(msg).strip()
        if entrada == '':
            print('\033[31mENTRE COM UM VALOR NÃO NULO\033[m')
            continue
        else:
            break
    return entrada
            


def novo_produto():
    novo_produto_nome = verifica_entrada_str('Digite o nome do novo produto: ')
    novo_produto_codigo = verifica_entrada_str('Digite o código do novo produto: ')
    if verifica_se_produto_existe(novo_produto_codigo):
        print('\033[31mO PRODUTO JÁ CONSTA NO BANCO DE DADOS')
        return None
    else:
        while True:
            novo_produto_preco = verifica_real('Digite o preço unitário do novo produto[APENAS POSITIVO]:')
            if novo_produto_preco < 0:
                print('\033[31mNÃO SÃO ACEITOS VALORES NEGATIVOS\033[m')
                continue
            else:
                break
        while True:
                novo_produto_quant = verifica_inteiro('Digite a quantidade do novo produto em estoque: ')
                if novo_produto_quant < 0:
                    print('\033[31mNÃO SÃO ACEITOS VALORES NEGATIVOS\033[m')
                    continue
                else:
                    break
        produto = [novo_produto_codigo,novo_produto_nome,novo_produto_preco,novo_produto_quant]
        return produto


def criacao_db_mercado():
    try:
        conexao = pymysql.connect(
        host = 'localhost',
        user = 'root',
        passwd= ''
        )
        cursor = conexao.cursor()
        cursor.execute('CREATE DATABASE supermercadodb')
        db_mercado = ('supermercadodb',)
        return db_mercado
    except:
        return None
    

def existe_db_mercado(nome_db):
    try:
        conexao = pymysql.connect(
            host = 'localhost',
            user = 'root',
            passwd= ''
        )
        cursor = conexao.cursor()
        cursor.execute('SHOW DATABASES')
        for db in cursor:
            if nome_db == db:
                return True
        return False
    except:
        return None
    


def criar_tabela_db():
    conexao = pymysql.connect(
    host= 'localhost',
    user = 'root',
    passwd= '',
    database= 'supermercadodb'
    )
    
    cursor = conexao.cursor()
    cursor.execute('CREATE TABLE produtos(codigo_produto VARCHAR(255) PRIMARY KEY, nome_produto VARCHAR(255), preco_unit FLOAT, quantidade_produto INTEGER)')

def verifica_se_produto_existe(codigo_produto):
    try:
        conexao = pymysql.connect(
        host= 'localhost',
        user = 'root',
        passwd= '',
        database= 'supermercadodb'
        )
        cursor = conexao.cursor()
        cursor.execute('SELECT * FROM produtos')
        resultado = cursor.fetchall()
        for p in resultado:
            if codigo_produto == p[0]:
                return True
        return False
    except:
        print('\033[31mALGO DEU ERRADO NA VERIFICAÇÃO\033[m')


def inserir_dados_tabela_db(produto):
    try:
        conexao = pymysql.connect(
        host= 'localhost',
        user = 'root',
        passwd= '',
        database= 'supermercadodb'
        )
        cursor = conexao.cursor()
        valores = [(produto[0],produto[1],produto[2],produto[3])]
        cursor.executemany('INSERT INTO produtos(codigo_produto,nome_produto,preco_unit,quantidade_produto) VALUES (%s,%s,%s,%s)',valores)
        conexao.commit()
        time.sleep(2)
        print('\033[32mDADOS INSERIDOS NO BANCO DE DADOS\033[m')
    except:
        print('\033[31mALGO DEU ERRADO NA INSERÇÃO DE DADOS\033[m')


def atualizar_quant_produto_db(cod_produto,quant_produto):
    try:
        conexao = pymysql.connect(
        host= 'localhost',
        user= 'root',
        passwd= '',
        database= 'supermercadodb'
        )
        cursor = conexao.cursor()
        valores = [(quant_produto,cod_produto)]
        operacao = verifica_inteiro('Qual operação você deseja realizar [1 para aumentar quantidade em estoque,2 para diminuir quantidade em estoque]: ')
        if operacao == 1:
            cursor.executemany('UPDATE produtos SET quantidade_produto = quantidade_produto + %s WHERE codigo_produto = %s',valores)
            conexao.commit()
            time.sleep(2)
            print('\033[32mATUALIZAÇÃO FEITA COM SUCESSO!\033[m')
        elif operacao == 2:
            cursor.executemany('UPDATE produtos SET quantidade_produto = quantidade_produto - %s WHERE codigo_produto = %s',valores)
            conexao.commit()
            time.sleep(2)
            print('\033[32mATUALIZAÇÃO FEITA COM SUCESSO!\033[m')
        else:
            print('\033[31mPOR FAVOR, INSIRA UMA DAS OPERAÇÕES VÁLIDAS\033[m')
    except:
        print('\033[31mALGO DEU ERRADO NA INSERÇÃO DE DADOS\033[m')


def atualiza_preco_produto(cod_produto, novo_preco):
    try:
        conexao = pymysql.connect(
            host = 'localhost',
            user = 'root',
            passwd= '',
            database = 'supermercadodb'
        )
        cursor = conexao.cursor()
        valores = [(novo_preco,cod_produto)]
        cursor.executemany('UPDATE produtos SET preco_unit = %s WHERE codigo_produto = %s',valores)
        conexao.commit()
        time.sleep(2)
        print('\033[32mATUALIZAÇÃO FEITA COM SUCESSO!\033[m')
    except:
        print('\033[31mALGO DEU ERRADO NA INSERÇÃO DE DADOS\033[m')




def consultar_produtos():
    conexao = pymysql.connect(
        host = 'localhost',
        user = 'root',
        passwd= '',
        database= 'supermercadodb'
    )
    cursor = conexao.cursor()
    cursor.execute('SELECT * FROM produtos')
    resultado = cursor.fetchall()
    for produto in resultado:
        time.sleep(2)
        print(f'Código do Produto: {produto[0]}\nNome do Produto: {produto[1]}\nPreço: R${produto[2]}\nQuantidade {produto[3]}')
        print()


def remover_produto(codigo_produto):
    try:    
        conexao = pymysql.connect(
            host= 'localhost',
            user = 'root',
            passwd= '',
            database= 'supermercadodb'
        )
        cursor = conexao.cursor()
        cursor.execute('DELETE FROM produtos where codigo_produto = %s',codigo_produto)
        conexao.commit()
        time.sleep(2)
        print('\033[32mA REMOÇÃO DO PRODUTO FOI FEITA COM SUCESSO!\033[m')
    except:
        print('\033[31mALGO DEU ERRADO NA REMOÇÃO DO PRODUTO\033[m')








