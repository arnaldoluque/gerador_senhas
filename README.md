# Gerador de Senhas Simples 🔐

Um gerador de senhas seguro e simples desenvolvido em Python, ideal para criar passwords fortes de forma rápida e prática.

## 📋 Sobre o Projeto

O **Gerador de Senhas** é um script leve e eficiente que utiliza o módulo `secrets` (recomendado para geração de senhas criptograficamente fortes) combinado com `random` para embaralhar os caracteres, garantindo maior aleatoriedade e segurança.

O programa permite ao usuário definir o tamanho da senha desejada (com mínimo de 8 caracteres) e gera automaticamente uma senha alfanumérica forte.

## ✨ Funcionalidades

- Geração de senhas seguras usando `secrets.choice`
- Embaralhamento adicional dos caracteres para maior imprevisibilidade
- Interface simples via linha de comando
- Validação do tamanho mínimo (8 caracteres)
- Tratamento de erros para entradas inválidas
- Totalmente personalizável (tamanho da senha)

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- `secrets` — para geração criptograficamente segura
- `string` — para conjunto de caracteres
- `random` — para shuffle da senha

## 🚀 Como Usar

1. Clone o repositório:
   ```bash
   git clone https://github.com/seuusuario/gerador_senhas.git
