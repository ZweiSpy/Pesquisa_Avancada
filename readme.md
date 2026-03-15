# 🕵️‍♂️ ZBot Pesquisa Avançada (Projeto Arquiteto)

O **ZBot Pesquisa Avançada** é um motor de busca desktop offline, desenvolvido em Python, focado em varredura profunda de dados. Ele foi criado para automatizar a localização de informações críticas (como CNPJs, códigos de referência, ativos ou termos contratuais) perdidas em meio a milhares de arquivos desestruturados e com nomenclaturas genéricas.

Este módulo faz parte do ecossistema do **Projeto Arquiteto**, focando em eficiência, processamento local (sem dependência de APIs em nuvem) e precisão em arquivos financeiros e fiscais.

## ✨ Principais Funcionalidades

* **Extração Multiformato:** Lê e extrai texto puro de arquivos `.txt`, `.xml` (estruturas de NFe), `.xlsx` (planilhas complexas) e `.pdf` (documentos multicamadas).
* **Busca Ninja (Regex):** Capacidade de encontrar dados como CNPJs e CPFs ignorando formatações, pontuações invisíveis ou espaços em branco gerados por quebras de linha em PDFs.
* **Lógica Avançada (E / OU):** Suporte à busca de múltiplos termos simultâneos.
  * **Regra OU:** Encontra arquivos que contenham pelo menos um dos termos (Ex: `BBAS3, CMIG4`).
  * **Regra E:** Funil estrito, retornando apenas arquivos que contenham todos os termos informados (Ex: `Contrato, BPO, 2026`).
* **Interface Gráfica (GUI):** Interface limpa e responsiva construída com `Tkinter`, operando em *Dark Mode*.
* **Processamento Assíncrono:** Utilização de `threading` para varrer milhares de arquivos sem congelar a interface de usuário.
* **Links Dinâmicos:** Resultados gerados com hiperlinks que abrem o arquivo encontrado diretamente pelo leitor padrão do sistema operacional com um único clique.

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **Tkinter** (Interface Gráfica nativa)
* **PyMuPDF / fitz** (Motor de extração de PDFs em alta velocidade)
* **Pandas & Openpyxl** (Manipulação e leitura profunda de dados em Excel)
* **Expressões Regulares (re)** (Sanitização e busca exata de padrões)

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
Para rodar o código-fonte, você precisará do Python instalado e de um ambiente virtual configurado.

### 1. Clonando o Repositório e Preparando o Ambiente
```bash
# Clone o repositório
git clone [https://github.com/SeuUsuario/zbot-pesquisa-avancada.git](https://github.com/SeuUsuario/zbot-pesquisa-avancada.git)

# Entre na pasta do projeto
cd zbot-pesquisa-avancada

# Crie o ambiente virtual (Recomendado)
python -m venv venv

# Ative o ambiente virtual (Windows)
.\venv\Scripts\activate