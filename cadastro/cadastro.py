import tkinter as tk
from tkinter import messagebox
import sqlite3


#logica para o banco de dados

def conectar_banco():
    """Conecta ao banco de dados ou cria um novo se não existir."""
    conn = sqlite3.connect('cadastro_usuarios.db')
    cursor = conn.cursor()
    # Cria a tabela se ela ainda não existir
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            telefone TEXT
        )
    ''')
    conn.commit()
    return conn, cursor

def inserir_usuario(nome, email, telefone):
    """Insere um novo usuário na tabela."""
    conn, cursor = conectar_banco()
    try:
        cursor.execute("INSERT INTO usuarios (nome, email, telefone) VALUES (?, ?, ?)",
                       (nome, email, telefone))
        conn.commit()
        messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
    except sqlite3.IntegrityError:
        messagebox.showerror("Erro", "Email já cadastrado. Por favor, use outro.")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")
    finally:
        conn.close()

def visualizar_usuarios():
    """Busca e retorna todos os usuários cadastrados."""
    conn, cursor = conectar_banco()
    cursor.execute("SELECT * FROM usuarios")
    registros = cursor.fetchall()
    conn.close()
    return registros


def limpar_tabela():
    """Deleta todos os registros da tabela de usuários."""
    conn, cursor = conectar_banco()
    cursor.execute("DELETE FROM usuarios")
    conn.commit()
    conn.close()
    messagebox.showinfo("Limpeza", "Todos os usuários foram removidos.")


# --- 2. Funções da Interface Gráfica ---

def cadastrar():
    """Função para ser chamada pelo botão de cadastro."""
    nome = entry_nome.get()
    email = entry_email.get()
    telefone = entry_telefone.get()

    if not nome or not email:
        messagebox.showwarning("Atenção", "Os campos Nome e Email são obrigatórios.")
        return

    inserir_usuario(nome, email, telefone)
    limpar_campos()
    atualizar_lista()

def mostrar_usuarios():
    """Mostra os usuários em uma nova janela de texto."""
    janela_usuarios = tk.Toplevel(root)
    janela_usuarios.title("Usuários Cadastrados")

    text_box = tk.Text(janela_usuarios, height=15, width=50)
    text_box.pack(padx=10, pady=10)

    usuarios = visualizar_usuarios()
    if not usuarios:
        text_box.insert(tk.END, "Nenhum usuário cadastrado.")
    else:
        for user in usuarios:
            text_box.insert(tk.END, f"ID: {user[0]}, Nome: {user[1]}, Email: {user[2]}, Telefone: {user[3]}\n")

    text_box.config(state=tk.DISABLED) # Impede a edição do texto

def limpar_campos():
    """Limpa o conteúdo dos campos de entrada."""
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)

def atualizar_lista():
    """Atualiza a lista de usuários mostrada no console."""
    print("\n--- Lista de Usuários Atualizada ---")
    usuarios = visualizar_usuarios()
    for user in usuarios:
        print(f"ID: {user[0]}, Nome: {user[1]}, Email: {user[2]}, Telefone: {user[3]}")
    print("-------------------------------------")

# --- 3. Configuração da Janela Principal (Tkinter) ---

# Cria a janela principal
root = tk.Tk()
root.title("Sistema de Cadastro")

# Cria e posiciona os elementos de entrada (labels e entry)
tk.Label(root, text="Nome:").grid(row=0, column=0, padx=10, pady=5)
entry_nome = tk.Entry(root, width=40)
entry_nome.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Email:").grid(row=1, column=0, padx=10, pady=5)
entry_email = tk.Entry(root, width=40)
entry_email.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Telefone:").grid(row=2, column=0, padx=10, pady=5)
entry_telefone = tk.Entry(root, width=40)
entry_telefone.grid(row=2, column=1, padx=10, pady=5)

# Cria e posiciona os botões
btn_cadastrar = tk.Button(root, text="Cadastrar", command=cadastrar)
btn_cadastrar.grid(row=3, column=0, columnspan=2, pady=10)

btn_mostrar = tk.Button(root, text="Mostrar Usuários", command=mostrar_usuarios)
btn_mostrar.grid(row=4, column=0, columnspan=2, pady=5)

btn_limpar_banco = tk.Button(root, text="Limpar Banco de Dados", command=limpar_tabela, fg="red")
btn_limpar_banco.grid(row=5, column=0, columnspan=2, pady=5)

# Inicia o loop principal da interface
conectar_banco() # Garante que o banco de dados e a tabela existem ao iniciar
root.mainloop()


    
