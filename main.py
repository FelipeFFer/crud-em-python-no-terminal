import sqlite3

def conectar():
    return sqlite3.connect('dados.db')

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contatos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def menu():
    print('\n CRUD em Python + SQLite')
    print('1. Inserir (Create)')
    print('2. Listar (Read)')
    print('3. Atualizar (Update)')
    print('4. Deletar (Delete)')
    print('5. Sair')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        nome = input('Digite o nome: ')
        email = input('Digite o email: ')
        conn = conectar()
        conn.execute('INSERT INTO contatos (nome, email) VALUES (?, ?)', (nome, email))
        conn.commit()
        conn.close()
        print('Salvo!')

    elif opcao == '2':
        conn = conectar()
        cursor = conn.execute('SELECT * FROM contatos')
        for linha in cursor.fetchall():
            print(f'ID: {linha[0]}, Nome: {linha[1]}, Email: {linha[2]}')
        conn.close()

    elif opcao == '3':
        id_u = input('ID do contato para editar: ')
        novo_email = input('Novo email: ')
        conn = conectar()
        conn.execute('UPDATE contatos SET email = ? WHERE id = ?', (novo_email, id_u))
        conn.commit()
        conn.close()
        print('Atualizado!')

    elif opcao == '4':
        id_u = input('ID do contato para Deletar: ')
        conn = conectar()
        conn.execute('DELETE FROM contatos WHERE id = ?', (id_u,))
        conn.commit()
        conn.close()
        print('Deletado!')

    elif opcao == '5':
        print('Fui!')
        return

if __name__ == '__main__':
    criar_tabela()
    while True:
        menu()