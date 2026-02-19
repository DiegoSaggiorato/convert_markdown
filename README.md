# Conversor Markdown para DOCX

Este projeto fornece uma ferramenta simples com interface gráfica (GUI) em Python para converter arquivos Markdown (.md) em documentos Microsoft Word (.docx).

## Funcionalidades

- **Interface Gráfica**: Fácil de usar, criada com `tkinter`.
- **Conversão Automática**: Utiliza `htmldocx` para transformar o conteúdo Markdown em DOCX.
- **Suporte a Elementos**: Converte tabelas, blocos de código e formatação básica de Markdown.

## Requisitos

- Python 3.x
- Bibliotecas listadas em `requirements.txt`

## Instalação

1. Clone este repositório ou baixe os arquivos.
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como Usar

1. Execute o script principal:

```bash
python convert_markdown.py
```

2. Na janela que abrir:
    - Clique em **"Abrir"** para selecionar seu arquivo Markdown de entrada.
    - O caminho de saída será sugerido automaticamente (mesmo nome, extensão .docx). Você pode alterá-lo clicando em **"Salvar Como"**.
    - Clique em **"Converter"**.

3. Uma mensagem de sucesso confirmará a criação do arquivo DOCX.

## Estrutura do Projeto

- `convert_markdown.py`: Script principal da aplicação.
- `requirements.txt`: Lista de dependências do projeto.
- `.gitignore`: Arquivos ignorados pelo Git.

---
Desenvolvido com Python e Tkinter.
