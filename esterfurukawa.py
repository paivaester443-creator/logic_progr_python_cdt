'''
COMO FRITAR BATATA FRITA;

Passo 1: Pegar uma panela funda, para que o óleo nâo caia e seja mais fácil de manusear a batata.
Passo 2: Pegar o óleo de cozinha e colocar o óleo em relação ao tamanho da porção de batata (normalmente 500ml a 1L)
Passo 3: Com o óleo já na panela você vai colocar a panela na boca do fogão que voê deseja usar, e então liga-lá
Passo 4: Espere o óleo esquentar, mas tomando cuidado para não queima-ló.
Passo 5: Enquanto o óleo esquenta pegue o saco de batata e o abra.
Passo 6: Quando o óleo estiver no ponto de fervura ideal, jogue uma pequena quantidade de batata(a batata tem que ficar coberta pelo óleo,
então não utrapasse a linha do óleo).
Passo 7: Deixe a batata fritando até ela ficar dourada!
Passo 8: Assim que a batata estiver dourado e durinha pegue um utencílio de sua preferência (como garfo ou espátula).
Passo 9: Deixe a batata frita tirando o óleo em um pote ou prato (ou recipiente de sua preferência) com papel toalha para que não fique oleosa.
passo 10: Coloque sal ou o tempero ou molho de sua preferência



'''



def fritar_batata(tipo_porção):
    print('\n===🍟 Como fritar uma porção de batata - Simples e rápido 🍟 ===\n')
    print('1. Pegar uma panela funda, para que o óleo nâo caia e seja mais fácil de manusear a batata.')
    print('2. Pegar o óleo de cozinha e colocar o óleo em relação ao tamanho da porção de batata (normalmente 500ml a 1L)')
    print('3. Com o óleo já na panela você vai colocar a panela na boca do fogão que voê deseja usar, e então liga-lá')
    print('4. Espere o óleo esquentar, mas tomando cuidado para não queima-ló.')
    print('5. Enquanto o óleo esquenta pegue o saco de batata e o abra.')
    print('6. Quando o óleo estiver no ponto de fervura ideal, jogue uma pequena quantidade de batata(a batata tem que ficar coberta pelo óleo, então não utrapasse a linha do óleo).')
    print('7. Deixe a batata fritando até ela ficar dourada!')
    print('8. Assim que a batata estiver dourado e durinha pegue um utencílio de sua preferência (como garfo ou espátula).')
    print('9. Deixe a batata frita tirando o óleo em um pote ou prato (ou recipiente de sua preferência) com papel toalha para que não fique oleosa.')
    print('10. Coloque sal ou o tempero ou molho de sua preferência')

    if tipo_porção.lower() == 'tempo':
        resultado = 'Batata mole e crua'
    
    else:
        resultado = 'Batata no ponto ideal'

    return resultado

minha_batata = fritar_batata ('tempo')
print(f'Minha batata está: {minha_batata}')

def fazer_bolo(tipo_sabor):
    print('\n===🎂 Como fazer um bolo - Chocolate 🎂 ===\n')
    print('1- Pegar um pote')
    print('2- Pegar farinha e achocolatado')
    print('3- Adicionar três ovos')
    print('4- Adiconar 3/4 de xicaras de leite')
    print('5- Adiconar duas colheres de sopa de manteiga')
    print('6- Mexer muito bem')
    print('7- Forno pré-aquecido a 180 graus')
    print('8- Montar a forma com manteiga e farinha')
    print('9- Colocar o bolo no forno aquecido')
    print('10- Esperar o bolo ficar pronto')

    if tipo_sabor.lower() == 'chocolate':
       resultado = 'bolo de chocolate'
    else:
        resultado = 'bolo branco'

    return resultado 

meu_bolo = fazer_bolo('chocolate')
print(f'meu bolo está: {meu_bolo}')

def fritar_ovo(tipo_gema):
    print('\n===🍳 Como fritar um ovo de galinha - prático 🍳 ===\n')
    print('1- Pegar um ovo')
    print('2- Pegar uma frigideira')
    print('3- Ligue o fogão e coloque a frigideira')
    print('4- Adicione 1 colher de chá de manteiga')
    print('5- Quebre o ovo')
    print('6- Adicione uma pitada de sal a gosto')
    print('7- Vire o ovo com uma espátula')
    print('8- Deixe dourar até ficar no pronto')

    if tipo_gema.lower() == 'mole':
       resultado = 'ovo frito com gema mole'
    else:
        resultado = 'gema firme'

    return resultado 

meu_ovo = fritar_ovo('mole')
print(f'meu ovo está: {meu_ovo}')

def passar_shampoo():
    print('\n1- Pegar o shampoo para o seu tipo de cabelo')
    print('2- Adicione uma quantidade do tamanho de uma moeda de 1 real em sua mão')
    print('3- Esfregue o couro cabeludo')
    print('4- Deixe agir por 1 minuto')
    print('5- Enxague bem seu cabelo')
    
def passar_condicionador():
    print('\n1- Após aplicar o shampoo pegue o condicionador')
    print('2- Aplique a quantidade nescessária apenas no comprimento e nas pontas')
    print('3- Massageie levemente os fios')
    print('4- Deixe agir por 3 minuto')
    print('5- Enxague bem seu cabelo')

def lavar_cabelo(usar_produtos=True):
    print("\n=== 💆‍♀️ Começando a lavar o cabelo 💆‍♀️ ===\n")
    print("1. Molhar o cabelo")

    print("2. Passo do Shampoo:")
    passar_shampoo()
    
    if usar_produtos:
        print("3. Passo do Condicionador:")
        passar_condicionador()

    
    print("4. Secar o cabelo levemente com a toalha")
    return 'Cabelos limpos e macios'
 
cabelo_pronto = lavar_cabelo(usar_produtos=True)
print(f"Resultado: {cabelo_pronto}")

def trocar_pneu(lado_pneu):
    print('\n=== 🚕 Como trocar pneu 🚕 ===\n')
    print('1- pegue ferramentas')
    print('2- procure onde foi a falha')
    print('3- destrave os parafusos')
    print('4- retire o pneu com cuidado')
    print('5- coloque um pneu novo')
    print('6- recoloque os parafusos')
    print('7- teste para ver se está apropriado para continuar a viagem')

    if lado_pneu.lower() == 'lado direito':
       resultado = 'lado direito do carro com pneu trocado'
    else:
        resultado = 'pneu murcho'

    return resultado 

meu_pneu = trocar_pneu ('lado direito')
print(f'meu pneu está: {meu_pneu}')

def fazer_hamburguer(ponto_carne):
    print('\n=== 🍔 Como fazer um hamburguer - simples 🍔 ===\n')
    print('1- Pegue uma carne de sua preferêcia')
    print('2- Coloque na chapa')
    print('3- Deixe até ficar bem passada')
    print('4- Coloque queijo por cima')
    print('5- Monte ele com pão, queijo, alface e molhos')

    if ponto_carne.lower() == 'bem passada':
       resultado = 'hamburguer com carne bem passada'
    else:
        resultado = 'mal passada'

    return resultado 

meu_hamburguer = fazer_hamburguer ('bem passada')
print(f'meu hamburguer está: {meu_hamburguer}')