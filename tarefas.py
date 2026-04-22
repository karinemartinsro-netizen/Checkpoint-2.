import json, time, os
from rich.table import Table
from rich.console import Console

console = Console()

lista_tarefas = []


def adicionar_tarefas (descricao) :
    tarefas = {"descricao": descricao, "concluida" : False}
    lista_tarefas.append(tarefas)
    

def listar_tarefas ():
    if not lista_tarefas:
        console.print("[yellow]A lista está vazia, adicione uma tarefa . 🙄[/yellow]")
        return
    
    
    tabela = Table(title= "Minhas Tarefas", show_header=True, header_style="bold magenta")
    tabela.add_column("ID",justify="center", style="cyan")
    tabela.add_column("Status", justify="center")
    tabela.add_column("Descrição", style="white")
    
    for i, tarefa in enumerate(lista_tarefas) :
        
        status="[green]✅[/green]" if tarefa["concluida"] else "[red]❌[/red]"
        cor_texto="strike dim" if tarefa ["concluida"] else "bold"
        
        tabela.add_row(str(i), status, f"[{cor_texto}]{tarefa['descricao']}[/]")
        
    console.print(tabela)
    

def concluir_tarefa(indice):
    global lista_tarefas
    lista_tarefas[indice]["concluida"]= True
    
        
def salvar_tarefas():
    with open("dados.json", "w") as arquivo:
        json.dump(lista_tarefas, arquivo)
        
        
        
def carregar_dados():
    global lista_tarefas
    try:
        with open ("dados.json" , "r") as arquivo:
            lista_tarefas = json.load(arquivo) 
            
    except FileNotFoundError:
        lista_tarefas=[]
        
def limpar_historico():
    global lista_tarefas
    lista_tarefas.clear()

def deletar_uma_tarefa():
    global lista_tarefas
    if not lista_tarefas:
        console.print("A lista está vazia! ")
        return
    console.print ("\n[bold]Selecione uma tarefa para excluir:[/]")
    for i, tarefa in enumerate(lista_tarefas) :
            descricao = tarefa['descricao']
            status = "✅" if tarefa ['concluida'] else "❌"

            console.print (f"[cyan]{i}[/] - {status} {descricao}")

    try:
        indice = int(console.input("\n[bold]Digite o número da tarefa que quer excluir:[/] "))        

        tarefa_removida = lista_tarefas.pop(indice)
        console.print(f"[bold green]Feito, tarefa {tarefa_removida} deletada ![/]")

    except:
        console.print("[bold red]⚠ Digite uma opção válida .[/]")    
    