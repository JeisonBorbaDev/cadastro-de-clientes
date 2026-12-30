# Cadastro de Clientes

Aplicação de linha de comando em Python para cadastrar clientes e salvar os dados localmente em um arquivo JSON.

## Requisitos

- Python 3.9 ou superior
- Nenhuma dependência externa

## Como executar

No computador ou em um aplicativo de Python para smartphone, execute na pasta do projeto:

```bash
python clientes.py
```

Informe nome, contato, endereço e documentação. Cada cadastro é acrescentado ao arquivo `clientes.json`, criado na mesma pasta do script. Os registros anteriores são mantidos.

## Privacidade dos dados

O arquivo JSON fica em texto simples e pode conter dados pessoais. Ele é ignorado pelo Git para evitar envio acidental ao repositório, mas não é criptografado. Proteja o dispositivo e não compartilhe esse arquivo. Em smartphones, a localização e o acesso à pasta dependem do aplicativo Python utilizado.
