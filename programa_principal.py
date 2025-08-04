#####################################
# CABECALHO

######################################
#	NOME DO SCRIPT (.py)
#	OBJETIVO DO SCRIPT -  Criar um sistema de supermercado que armazena estoque, código do produto, nome do produto, dá baixa no produto e permite também adicionar produtos em PYTHON
#	AUTOR: Artur Holanda Fernandes Almeida
#	DATA CRIAÇAO: 03.08.2025 - 
#	DESCRIÇAO:
#	EXEMPLO DE USO: 
#	ALTERAÇOES:
#######################################

######################################
## ESTRUTURA BASICA

#	IMPORTAR AS BIBLIOTECAS
import funcoes,os


#	DEFINIR FUNCOES

#	DEFINIR/INICIALIZAR (OPERANDOS) VARIAVEIS
opcao = quantidade_produto = preco_produto = 0
cod_produto = ''
#	ENTRADA(S)


# SAIDA(S)


# AUX

##	MENU DE APRESENTACAO DO PROGRAMA
os.system('cls')
funcoes.msg_inicial('SISTEMA DO SUPERMERCADO ARTURMIX')
######################################
# 	CORPO BASICO DO PROGRAMA
db_mercado = ('supermercadodb',)
if funcoes.existe_db_mercado(db_mercado) == False:
    funcoes.criacao_db_mercado()
    funcoes.criar_tabela_db()

while True:
    funcoes.menu()
    opcao = funcoes.verifica_inteiro('Escolha uma opção: ')
    if opcao == 1:
        novo_produto = funcoes.novo_produto()
        funcoes.inserir_dados_tabela_db(novo_produto)
    elif opcao == 2:
        cod_produto = funcoes.verifica_entrada_str('Insira o código do produto: ')
        quantidade_produto = funcoes.verifica_inteiro('Insira a quantidade do produto a ser incrementada: ')
        funcoes.atualizar_quant_produto_db(cod_produto,quantidade_produto)
    elif opcao == 3:
        funcoes.consultar_produtos()
    elif opcao == 4:
        cod_produto = funcoes.verifica_entrada_str('Insira o código do produto a ser removido: ')
        if funcoes.verifica_se_produto_existe(cod_produto):
            funcoes.remover_produto(cod_produto)
        else:
            print('\033[31mO PRODUTO NÃO CONSTA NO BANCO DE DADOS\033[m')
    elif opcao == 5:
        cod_produto = funcoes.verifica_entrada_str('Insira o código do produto a ter seu preço alterado: ')
        if funcoes.verifica_se_produto_existe(cod_produto):
            preco_produto = funcoes.verifica_real('Insira o novo preço do produto: ')
            funcoes.atualiza_preco_produto(cod_produto,preco_produto)
        else:
            print('\033[31mO PRODUTO NÃO CONSTA NO BANCO DE DADOS\033[m')
    elif opcao == 6:
        break
    else:
        print('\033[31mDIGITE UMA OPÇÃO VÁLIDA\033[0m')
###################################

## SAIDA DE APRESENTAÇÃO


### SAIDA DE FINALIZAÇÃO
funcoes.msg_final()