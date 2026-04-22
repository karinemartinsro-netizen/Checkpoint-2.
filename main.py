import json, time, os
from rich.console import Console
from rich.panel import Panel
from tarefas import adicionar_tarefas, listar_tarefas, carregar_dados, salvar_tarefas, concluir_tarefa, limpar_historico, deletar_uma_tarefa





TIME = 3
console = Console()
carregar_dados()
    
while True : 
       
    console.print(Panel.fit(
        "[bold cyan]1.[/] Adicionar Tarefa ➕\n"
        "[bold cyan]2.[/] Mostrar Lista 🤓\n"
        "[bold cyan]3.[/] Concluir Tarefa 😍\n"
        "[bold cyan]4.[/] Apagar histórico da lista de tarefas? 😭\n"
        "[bold red]5.[/] Sair",
        title="[bold white]LISTA DE TAREFAS 📝[/]",
        border_style="bright_blue"
    ))
    
    try:
        opcao = int(console.input("[bold yellow]ESCOLHA UMA OPÇÃO:[/] "))
        
        if opcao == 1:
          nova_tarefa = console.input("Digite a tarefa que vamos incluir na sua lista :")
          adicionar_tarefas(nova_tarefa)
          salvar_tarefas()
          print("Adicionada á lista !")
          console.print("[bold green]Tarefa adicionada á lista ! 🎉")
          
          
        elif opcao == 2:
            listar_tarefas()
            
            
        elif opcao == 3:
           
            listar_tarefas()
            try:
                indice = int(console.input("\n[bold yellow]Digite o ID para concluir:[/] "))
                concluir_tarefa(indice)
                salvar_tarefas()
                console.print("[bold green]Isso aí! Mais um objetivo alcançado! 🏆[/]")
            except (ValueError, IndexError):
                console.print("[bold red]Índice inválido![/] Tente novamente.")
        
        elif opcao == 4:
            deletar_uma_tarefa()
            salvar_tarefas()
            console.print("[bold cyan] Lista de tarefas atualizada! ✨💾 [/]")
                   
                
        elif opcao == 5:
            print("❤️❤️❤️ Encerrando sua lista de tarefas preferida! ❤️❤️❤️ ") 
            break
        
        else:
            print("Opção inválida, tente novamente . ")    
            
        time.sleep(TIME)
        os.system('cls' if os.name == 'nt' else 'clear') 
            
          
    except ValueError:
        print("Por favor, digite apenas números do menu de opções")
        time.sleep(TIME)
        os.system('cls' if os.name == 'nt' else 'clear')