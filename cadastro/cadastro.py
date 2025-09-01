import tkinter as tk
from tkinter import messagebox
import sqlite3

#Logica do banco de dados
def conectar_banco(): """Conecta a um banco de dados ou cria um novo se não exustir"""
    conn = sqlite3.connect('cadastro_usuarios.db')
    cursor = conn.cursor() #Crias sa tabelas se elas ainda não existirem
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                telefone TEXT)
               ''')
    conn.commit()
    return conn,cursor

def inserir_usuario(nome,email,telefone):
    """Insere um novo usuário na tabela."""
    conn, cursor = conectar_banco()
    try:
        cursor.execute("INSERT INTO usuarios (nome,email,telefone) VALUES( ?,?,?)",
                       (nome,email,telefone))
        conn.commit()

messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
    except Exception as e:
messagebox.showerror("Erro", "Email já cadastrado.por favor use outro.")
    except Exception as e:
messagebox.showerror("Erro",f"Ocorreu um erro: {e}")
    finally:
        conn.close()

def visualizar_usuarios(): """Busca e retorna todos os usuarios"""
    conn, cursor = conectar_banco()
    cursor.execute("SELECT * FROM usuarios")
    registros = cursor.fetchall()
    conn.close()
    return registros

def limpar_tabela(): """Deleta todos os registros de tabela de usuario"""
    conn, cursor  = conectar_banco()
    cursor.execute("DELETE FROM usuarios")
    conn.commit()
    conn.close()
    messagebox.showinfo("limpeza", "Todos os usuarios foram removidos")

# Funçoes da interface grafica




        










#iniciar o loop prncipal da interface


    