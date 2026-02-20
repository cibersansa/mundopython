#types of AI:
#logic N RULE BASED AI (symbolic reasoning) - gofai GOOD OL' FASHIONED AI
#Machine learning

#GOFAI recebe regras, lógica e aninhamentos de if/else
#"""exemplo: jogo da velha:
# 1 - se alguém tem uma "ameaça" dois na linha, tome o quadrado restante
# 2 - se um movimento cria um "garfo" para criar duas ameaças de uma vez só, jogue ela
# 3 - pegue o quadrado do centro se estiver livre, se não...
# 4 - se o seu oponente jogou em um canto, jogue no outro, se não...
# 5 - pegue um canto vazio se existe, se não...
# 6 - pegue qualquer quadrado vazio
#
# não é uma solução para problemas complexos, pois não resolve votações complexas
# nem reconhece padrões, esse ia é tão esperto quanto as proprias regras
# mas não pode prever ou reolver nada alé das suas regras criadas na pedra
# e não aprende com os seus erros
#
# não serve para resolver problemas sem solução final ou duas listas enormes de regras
#
# MACHINE LEARNING
# um computador encontra padrões em data e melhora as suas prórpias regras, aprende com datas históricas
# encontra dados e cria as suas proprias ferramentas
# e: streaming de musica, que seleciona a melhor
# O IA associa as preferencias musicais do usuário com outros do mesmo interesse
# vai de tudo, de segurança procurando malware até trade
# no mais básico: usa algoritmos programados para receber e analizar os dados recebidos
# para prever se os dados enviados são aceitaveis mais data = melhoria = inteligencia depois de um tempo

# 4 tipos de algoritmos para machine learning

# supervisionados: a máquina é ensinada por exemplo, o operador provê o algoritmo a maquina
# e sabemos que aquele set inclui as entradas e saidas desejadas e o algoritmo deve encontrar um meio
# de determinar como chegar nas entradas e saidas desejadas enquanto o operador sabe da resposta certa
# O algoritmo identifica padrões e mais tarde aprende por observação e faz previsão, o algoritmo fez as previsões e é
#corrigido pelo operador. esse processo continua até o algoritmo alcançar um nivel maior de acurácia e performace
#***************3 tipos principais**********

# 1 - Classificação: A maquina deve tirar uma conclusão dos valores observados e lembrar a qual categoria pertencem novas observações.
#EX: em caso de spam/ não spam, o programa deve olhar os dados e filtrar o e-mail de acordo

# 2 - Regressão: O programa deve estimar e entender a relação entre variáveis, a análise de regreção força
# uma variável dependente e uma série de outras variaveis mutáveis. tornando-a util para previsõees e predições

# 3 - Previsão: O algoritmo tenta fazer previsões do futuro com base em dados do presente e do passado e normalmente é utilizado para analisar tendencias

# semi-supervisionados:É similar ao processo supervisionado, mas usa tanto data conhecida quanto desconhecida.
#"conhecida" significa que vc entrega a máquina tanto o imput quanto o output esperado. É essencialmente informação que tem
# "tags" importantes para o algoritmo entender os dados
#"desconhecida" significa que vc entrega o imput sem o output conhecido. Cria a informação (conhecida) usando essa combinação,
#o aprendizado da máquina usa a data conhecida para tagear os dados não tageados


# não supervisionados: O algoritmo usa data para identificar padrões, não existe resposta chave ou operador para prover instruções,
# vc entrega a maquina input data, sem nenhum output, só alimentação aleatória de dados, a máquina determina a correlaçao e os relacionamentos
# ao analizar os dados disponíveis, em um processo de aprendizado não-supervisionado, o algoritmo é deixado para interpretar largos datasets e o
# algoritmo tenta organizar esses dados de certa maneira que tenta descrever a sua estrutura, significa pegar os dados e separar em cluster ou arranjar de forma que pareece mais organizado
# quanto mais dados, sua habilidadfe de tomar decisões com esses dados melhora gradualmente e se torna mais refinado

# ************** 2 tipos principais ****************

#- Clustering: Agrupa sets de dados similares baseados em um critério definido, é util para segmentar os dados em diferentes grupos e fazer uma análise
# em cada dataset para encontrar padrões

#- Dimension reduction: redução de dimensão também é utilizado para reduzir o número de variáveis sendo utilizado  para encontrar a informação exata requerida


# reforço: O algoritmo da maquina focado em teste e erro, ele aprende de eperiencias passadas e se adapta em resposta a situação
#buscando o melhor resultado, ela aprende um tipo/ segmentaçoes logicas. Não é importante entender cada classificação.


#algoritmos de machine learning
#redes neurais:

# 1 - Naive bayes Classifier -> algoritmo de aprendizado supervisionado:
#baseado no teorema de mayes e classifica cada valor como independente um do outro
#permite prever uma casse ou categoria baseada em um set de características usando probabilidade
#simples mas com boa performance e supera outros metodos mais sofisticados

# 2 - K Means -> algoritmo de aprendizado não supervisionado que é usado para categorizar e definir dados sem categoria ou grupos definidos
#O algoritmo procura grupos dentro dos dados com o numero de grupos representado pela "variavel chave (key=k)"
# depois trabalha por um iterator para conectar cada ponto de dado a um dos grupos chaves baseado nas características disponíves

# 3 - SVM: suport vector machine -> algoritmo de aprendizado supervisionado.
# esse modelo usa data utilizada para análise de classificação e regressão.
#basicamente: filtra os dados em categorias que se consegue provendo um grupo de exemplos de treino. cada grupo marcado como pertencente a um ou o outro das duas categorias.
#O algoritmo trabalha para construir um modelo que provê novos valores a uma categoria ou a outra.

# 4 - Regressão linear -> algoritmo de aprendizado supervisionado do tipo mais básico.
# nos permite entender a relação entre duas variáveis contínuas.

# 5 - Regressão logistica -> algoritmo de aprendizado supervisionado.
# foca em estimar a probabilidade de um evento ocorrer baseado em data anterior.
# é utilizado em variáveis dependentes de valores binários (0-1)

# 6 - Arvores de Decisão -> algoritmo de aprendizado supervisionado
# estrutura tipo gráfico que usa um métódo de ramos para mostrar todas as possibilidades na arvore.
# cada nodulo na arvore representa um teste em uma variável específica e cada galho é o resultado desse teste.

# 7 - floresta aleatória -> aprendizado supervisionado
# é um métódo de amostragem que combina multiplos algoritmos para gerar melhores resultados de classificação, regressão e outras atividades.
# individualmente são fracos, mas combinados produzem excelentes resultados.
# O algoritmo começa com uma arvore de decisões, o input é enviado ao topo e os dados vão "descendo" fragmentados em sets cada vez menores baseadls em variáveis bem especificas.

# 8 - Nearest neighbors (visinhos mais proximos) -> aprendizado supervisionado.
# "K nearest neighbor algorith" estima as chances de um ponto de data ser um membro de um grupo ou de outro.
# essencialmente olha os pontos de data ao redor de um unico ponto de data para determinar em que grupo ele está.
# ex iria olhar para a maioria dos pontos de dado para ver em qual grupo a maior parte dos grupos está.

# 9 - Rede neural - todo. é o algoritmo mais importante para machine learning no dia de hoje
# é um sistema de hardware e software arranjados similarmente ao cerebro humano.
# utilizados para métodos complexos como reconhecimento de escrita ou voz-para-texto
# é uma coleção de neurônios conectados com sinapses e possuem 3 partes.
#input - um ou vários
#hidden (se tiver multiplas camadas ocultas, é uma rede neural profunda)
#output - um ou varios.
#a rede neural aprende ao dar "peso" a cada sinapse e cada conecção.
# algumas redes neurais tbm possuem propagação retrógrada (backpropagation) que é uma técnica onde
# se retorna a sinapse e se corrige todos os pesos para ser mais certeiro de acordo com o erro de cada aprendizado.


#que algoritmos devo utilizar? escolher o algoritmo certo depende de vários fatores
# tamanho dos dados, qualidade e diversidade, respostas que querem da data.
# accurácia, tempo de treinamento, parametros e pontos de dados
#especificação de negocio, experimento e tempo

#todo programa consiste em treinamento e predição:
#mais comuns funções de ativação: linear, sigmoide e tangente hiperbolica
#treinamento é o uso de dados históricos e salva o que foi aprendido em um documento

#treinamento:
#criar a rede
#ler os dados de teste
#treinar a rede
#salvar o treinamento em um arquivo

#predição:
# restaurar a rede de treinamento do arquivo.
# passar um input novo
# observar o output

#input RGB hidden ACtivation function PReLU
#hidden Activation function Sigmoid output
#30000 iterações

#entregamos um exemplo de dados e algumas cores. e a cor dominante como vemos














