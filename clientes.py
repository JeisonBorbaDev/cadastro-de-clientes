"""Cadastro de clientes com armazenamento local em JSON."""

import json
from pathlib import Path


ARQUIVO_CLIENTES = Path(__file__).with_name("clientes.json")


class Cliente:
    """Representa um cliente e valida os dados informados."""

    def __init__(self, nome: str, contato: str, endereco: str, documentacao: str) -> None:
        self.nome = nome
        self.contato = contato
        self.endereco = endereco
        self.documentacao = documentacao

    def cadastrar(self) -> dict[str, str]:
        """Valida e retorna os dados do cliente prontos para salvar."""
        dados = {
            "nome": self.nome,
            "contato": self.contato,
            "endereco": self.endereco,
            "documentacao": self.documentacao,
        }

        if any(not valor.strip() for valor in dados.values()):
            raise ValueError("Todos os dados do cliente devem ser informados.")

        return {campo: valor.strip() for campo, valor in dados.items()}


def carregar_clientes() -> list[dict[str, str]]:
    """Carrega os cadastros existentes ou retorna uma lista vazia."""
    if not ARQUIVO_CLIENTES.exists():
        return []

    with ARQUIVO_CLIENTES.open("r", encoding="utf-8") as arquivo:
        clientes = json.load(arquivo)

    if not isinstance(clientes, list) or any(
        not isinstance(cliente, dict) for cliente in clientes
    ):
        raise ValueError("O arquivo clientes.json não contém uma lista válida de clientes.")

    return clientes


def salvar_clientes(clientes: list[dict[str, str]]) -> None:
    """Salva todos os cadastros no arquivo JSON local."""
    conteudo = json.dumps(clientes, ensure_ascii=False, indent=4)
    ARQUIVO_CLIENTES.write_text(conteudo + "\n", encoding="utf-8")


def main() -> None:
    nome = input("Digite o nome do cliente: ")
    contato = input("Digite o contato do cliente: ")
    endereco = input("Digite o endereço do cliente: ")
    documentacao = input("Digite a documentação do cliente: ")

    try:
        cliente = Cliente(nome, contato, endereco, documentacao).cadastrar()
        clientes = carregar_clientes()
        clientes.append(cliente)
        salvar_clientes(clientes)
    except ValueError as erro:
        print(erro)
    except json.JSONDecodeError as erro:
        print(f"O arquivo clientes.json contém JSON inválido: {erro}")
    except OSError as erro:
        print(f"Não foi possível acessar o arquivo de clientes: {erro}")
    else:
        print(f"Cadastro concluído! Total de clientes: {len(clientes)}")
        print(f"Arquivo salvo em: {ARQUIVO_CLIENTES}")


if __name__ == "__main__":
    main()
