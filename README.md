# Prática de TDD em Python

Este repositório contém um fragmento de software focado no gerenciamento (CRUD) de estudantes/clientes, desenvolvido utilizando a metodologia do **TDD (Test-Driven Development)** com ferramentas nativas do ecossistema Python.

## 🚀 Tecnologias e Ferramentas
* **Linguagem:** Python 
* **Framework de Testes:** unittest (Nativo)
* **Gerador de Documentação:** pydoc (Nativo)

## 🧪 Como Executar os Testes (TDD)

Como o projeto foi estritamente guiado por testes, você pode rodar a suíte inteira diretamente pelo terminal (sem necessidade de instalar pacotes externos):

```bash
python -m unittest discover -s tests
````

## Como Visualizar a Documentação do Código-Fonte

Toda a documentação técnica foi escrita seguindo o padrão de Docstrings do Python e pode ser exportada e visualizada em HTML utilizando o módulo nativo pydoc.

```bash
python -m pydoc -w app.student_service
````
