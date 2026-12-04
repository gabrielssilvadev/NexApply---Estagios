candidaturas = []

while True:
    print('=' * 40)
    print('NexApply - Estágios')
    print('=' * 40)
    print('1- Cadastrar candidatura: ')
    print('2- Listar candidaturas: ')
    print('3- Atualizar Status: ')
    print('0- Sair')
    print('=' * 40)

    opcao = input('Digite uma opcao: ')


    #CADASTRAR CANDIDATURAS
    if opcao == '1':
        print('\n--- NOVA CANDIDATURA ---')
        empresa = input('Digite o nome do empresa: ')
        vaga = input('Digite o nome do vaga: ')
        data = input('Digite a data da candidatura: ')

        candidatura = {
            'empresa': empresa,
            'vaga': vaga,
            'data': data,
            'status': 'Enviada'
        }
        candidaturas.append(candidatura)

        print('\n--- Candidatura cadastrada com sucesso ---')

    #LISTAR CONDIDATURAS
    elif opcao == '2':
        print('\n--- MINHAS CANDIDATURAS ---')

        if len(candidaturas) == 0:
            print('Nenhuma candidatura cadastrada')

        else:
            for i, candidatura in enumerate(candidaturas, start=1):
                print(f'\n Candidaturas {i}')
                print(f'Empresa: {candidatura["empresa"]}')
                print(f'Vaga: {candidatura["vaga"]}')
                print(f'Data {candidatura["data"]}')
                print(f'Status: {candidatura["status"]}')
            print(f'Total de candidaturas: {len(candidaturas)}')

    #ATUALIZAR STATUS
    elif opcao == '3':
        print('\n--- ATUALIZAR STATUS ---')

        if len(candidaturas) == 0:
            print('Nenhuma candidatura disponivel para atualização')

        else:
            for i, candidatura in enumerate(candidaturas, start=1):
                print(f'{i} - {candidatura["empresa"]} | {candidatura["vaga"]}')
            numero = int(input('\nQual vaga deseja atualizar?: '))

            if numero >=1 and numero <= len(candidaturas):
                print('\nEscolha o novo Status:')
                print('1- Enviada')
                print('2- Em análise')
                print('3- Teste técnico')
                print('4- Entrevista')
                print('5- Aprovado')
                print('6- Reprovado')

                status = input('Digite uma opcao: ')

                if status == '1':
                    candidaturas[numero - 1]['status'] = 'Enviada'
                elif status == '2':
                    candidaturas[numero - 1]['status'] = 'Em análise'
                elif status == '3':
                    candidaturas[numero - 1]['status'] = 'Teste técnico'
                elif status == '4':
                    candidaturas[numero - 1]['status'] = 'Entrevista'
                elif status == '5':
                    candidaturas[numero - 1]['status'] = 'Aprovado'
                elif status == '6':
                    candidaturas[numero - 1]['status'] = 'Reprovado'
                else:
                    print('Opcao de status invalida')
                    continue

                print('\nStatus atualizado com sucesso!')

            else:
                print('Numero de candidatura invalido')

    #SAIR DO SISTEMA
    elif opcao == '0':
        print('Saindo do sistema')
        break

    else:
        print('Opcao invalida. Tente novamente')
