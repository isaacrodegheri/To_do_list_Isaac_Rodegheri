import os
# Dados na memória
tasks = []
id = 1

# Limpar tela
def clear_screen(): 
    if os.name == 'nt': # Windows
        os.system('cls')
    else: # Mac or Linux
        os.system('clear')

# Adcionar tarefa
def add():
    global id
    task_name = input('\nDigite o que quer adicionar: ')
    if not task_name.strip():
        clear_screen()
        print('❌ Digite alguma tarefa!')
        print(32 * '-')
        return
    if len(task_name) < 2:
        clear_screen()
        print('❌ Digite mais de uma letra!')
        print(32 * '-')
        return
    new_task = {
        "id": id,
        "tarefa": task_name,
        "situação": 'Pendente'
    }
    tasks.append(new_task)
    clear_screen()
    print('✅Tarefa adcionada com sucesso!\n')
    print(f'ID: {new_task["id"]} | Tarefa: {new_task["tarefa"]} | Situação: {new_task["situação"]}')
    print(70 * '-')
    id += 1
    
# Listar tarefa
def to_list():
    clear_screen()
    if not tasks:
        print('Nenhuma tarefa cadastrada❗')
        print(31 * '-')
        return 
    for task in tasks:
        print(f'ID: {task["id"]} | Tarefa: {task["tarefa"]} | Situação: {task["situação"]}')
        print(70 * '-')
    input('\nClique qualquer tecla para voltar...')
    clear_screen()

# Marcar tarefa
def mark():
    clear_screen()
    try:
        if not tasks:
            print('A lista está vazia❗')
            print(32 * '-')
            return
        for task in tasks:
            print(f'ID: {task["id"]} | Tarefa: {task["tarefa"]} | Situação: {task["situação"]}')
            print(70 * '-')
        mark_task = int(input('\nDigite o "ID" da tarefa que deseja marcar como concluída: '))
        for task in tasks:
            if mark_task == task["id"]:
                if task["situação"] == "Concluída":
                    clear_screen()
                    print('Essa tarefa já está concluída❗')
                    print(70 * '-')                
                else:
                    task["situação"] = "Concluída"
                    clear_screen()
                    print('✅Tarefa marcada como concluída com sucesso!')
                    print(45 * '-')
                break
            else:
                clear_screen()
                print('❌ Digite um valor válido!')
                print(32 * '-')             
    except ValueError:
        clear_screen()
        print('❌ Digite um valor válido!')
        print(32 * '-')
        return
    
# Remover tarefa
def remove_task():
    clear_screen()
    if not tasks:
            print('A lista está vazia❗')
            print(32 * '-')
            return
    try:
        for task in tasks:
            print(f'ID: {task["id"]} | Tarefa: {task["tarefa"]} | Situação: {task["situação"]}')
            print(70 * '-')
        removed_task = int(input('\nDigite o "ID" da tarefa que deseja remover: '))
        for task in tasks:
            if task["id"] == removed_task:
                tasks.remove(task)
                print('\n✅Tarefa removida com sucesso!')
                input('\nClique qualquer tecla para voltar...')
                clear_screen()
                return
            
        clear_screen()
        print('❌ Digite um valor válido!')
        print(32 * '-')
    except ValueError:
        clear_screen()
        print('\n❌ Digite um valor válido!')
        return
    
# Resetar lista
def reset():
    global tasks
    global id
    if not tasks:
        clear_screen()
        print('A lista ja está vazia❗')
        print(70 * '-')
        return
    else:
        tasks = []
        id = 1
        clear_screen()
        print('✅Lista de tarefas resetada com sucesso!')
        input('\nClique qualquer tecla para voltar...')
        clear_screen()
        
# Menu
def menu():
    while True:
        try:
            print('📒 GERENCIAMENTO DE TAREFAS 📒\n')
            print(115 * '-')
            print('[1] Adcionar tarefa | [2] Listar tarefa | [3] Marcar como concluida | [4] Remover tarefa | [5] Resetar | [6] Sair')
            print(115 * '-')
            number_intered = int(input('\n➡︎  '))

            if number_intered == 1:
                add()
            if number_intered == 2:
                to_list()
            if number_intered == 3:
                mark()
            if number_intered == 4:
                remove_task()
            if number_intered == 5:
                reset()
            if number_intered == 6:
                break
            if number_intered not in (1, 2, 3, 4, 5, 6):
                clear_screen()
                print('❌ Digite uma opção valida!')
                print(31 * '-')
        except ValueError:
            clear_screen()
            print('❌ Digite uma opção valida!')
            print(31 * '-')

# Incicialização do programa
menu()
# Encerramento do programa
clear_screen()
print('Encerrando...')
