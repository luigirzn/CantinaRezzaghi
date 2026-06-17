from banco import Banco

class SistemaRestaurante:
    def __init__(self):
        self.db = Banco()

    #  CLIENTES 

    def cadastrar_cliente(self):
        nome = input("Nome: ")
        telefone = input("Telefone: ")

        self.db.cursor.execute(
            "INSERT INTO clientes(nome, telefone) VALUES (?, ?)",
            (nome, telefone)
        )

        self.db.conn.commit()
        print("Cliente cadastrado!")

    def listar_clientes(self):
        self.db.cursor.execute("SELECT * FROM clientes")
        clientes = self.db.cursor.fetchall()

        print("\nCLIENTES")
        for c in clientes:
            print(c)

    def alterar_cliente(self):
        id_cliente = input("ID do cliente: ")
        nome = input("Novo nome: ")
        telefone = input("Novo telefone: ")

        self.db.cursor.execute("""
            UPDATE clientes
            SET nome=?, telefone=?
            WHERE id=?
        """, (nome, telefone, id_cliente))

        self.db.conn.commit()
        print("Cliente alterado!")

    def excluir_cliente(self):
        id_cliente = input("ID do cliente: ")

        self.db.cursor.execute(
            "DELETE FROM clientes WHERE id=?",
            (id_cliente,)
        )

        self.db.conn.commit()
        print("Cliente excluído!")

    #  PRODUTOS 

    def cadastrar_produto(self):
        nome = input("Produto: ")
        preco = float(input("Preço: "))

        self.db.cursor.execute(
            "INSERT INTO produtos(nome, preco) VALUES (?, ?)",
            (nome, preco)
        )

        self.db.conn.commit()
        print("Produto cadastrado!")

    def listar_produtos(self):
        self.db.cursor.execute("SELECT * FROM produtos")
        produtos = self.db.cursor.fetchall()

        print("\nPRODUTOS")
        for p in produtos:
            print(p)

    def alterar_produto(self):
        id_produto = input("ID do produto: ")
        nome = input("Novo nome: ")
        preco = float(input("Novo preço: "))

        self.db.cursor.execute("""
            UPDATE produtos
            SET nome=?, preco=?
            WHERE id=?
        """, (nome, preco, id_produto))

        self.db.conn.commit()
        print("Produto alterado!")

    def excluir_produto(self):
        id_produto = input("ID do produto: ")

        self.db.cursor.execute(
            "DELETE FROM produtos WHERE id=?",
            (id_produto,)
        )

        self.db.conn.commit()
        print("Produto excluído!")

    # PEDIDOS 

    def cadastrar_pedido(self):
        cliente_id = int(input("ID Cliente: "))
        produto_id = int(input("ID Produto: "))
        quantidade = int(input("Quantidade: "))

        self.db.cursor.execute("""
            INSERT INTO pedidos(cliente_id, produto_id, quantidade)
            VALUES (?, ?, ?)
        """, (cliente_id, produto_id, quantidade))

        self.db.conn.commit()
        print("Pedido cadastrado!")

    def listar_pedidos(self):
        self.db.cursor.execute("""
        SELECT p.id,
               c.nome,
               pr.nome,
               p.quantidade
        FROM pedidos p
        JOIN clientes c ON c.id = p.cliente_id
        JOIN produtos pr ON pr.id = p.produto_id
        """)

        pedidos = self.db.cursor.fetchall()

        print("\nPEDIDOS")
        for p in pedidos:
            print(p)

    def alterar_pedido(self):
        id_pedido = input("ID Pedido: ")
        quantidade = input("Nova quantidade: ")

        self.db.cursor.execute("""
            UPDATE pedidos
            SET quantidade=?
            WHERE id=?
        """, (quantidade, id_pedido))

        self.db.conn.commit()
        print("Pedido alterado!")

    def excluir_pedido(self):
        id_pedido = input("ID Pedido: ")

        self.db.cursor.execute(
            "DELETE FROM pedidos WHERE id=?",
            (id_pedido,)
        )

        self.db.conn.commit()
        print("Pedido excluído!")

    #  MENUS 

    def menu_clientes(self):
        while True:
            print("""
1 - Cadastrar
2 - Listar
3 - Alterar
4 - Excluir
0 - Voltar
""")

            op = input("Opção: ")

            if op == "1":
                self.cadastrar_cliente()
            elif op == "2":
                self.listar_clientes()
            elif op == "3":
                self.alterar_cliente()
            elif op == "4":
                self.excluir_cliente()
            elif op == "0":
                break

    def menu_produtos(self):
        while True:
            print("""
1 - Cadastrar
2 - Listar
3 - Alterar
4 - Excluir
0 - Voltar
""")

            op = input("Opção: ")

            if op == "1":
                self.cadastrar_produto()
            elif op == "2":
                self.listar_produtos()
            elif op == "3":
                self.alterar_produto()
            elif op == "4":
                self.excluir_produto()
            elif op == "0":
                break

    def menu_pedidos(self):
        while True:
            print("""
1 - Cadastrar
2 - Listar
3 - Alterar
4 - Excluir
0 - Voltar
""")
            op = input("Opção: ")

            if op == "1":
                self.cadastrar_pedido()
            elif op == "2":
                self.listar_pedidos()
            elif op == "3":
                self.alterar_pedido()
            elif op == "4":
                self.excluir_pedido()
            elif op == "0":
                break

    def executar(self):
        while True:
            print("""
      <- CANTINA REZZAGHI's ->

1 - Clientes
2 - Produtos
3 - Pedidos
0 - Sair
""")

            op = input("Opção: ")

            if op == "1":
                self.menu_clientes()

            elif op == "2":
                self.menu_produtos()

            elif op == "3":
                self.menu_pedidos()

            elif op == "0":
                print("Sistema encerrado.")
                break

            else:
                print("Opção inválida!")

sistema = SistemaRestaurante()
sistema.executar()