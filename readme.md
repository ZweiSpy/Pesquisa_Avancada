# 🕵️‍♂️ ZBot Pesquisa Avançada (Projeto Arquiteto)

> **Repositório Oficial:** `https://github.com/ZweiSpy/Pesquisa_Avancada`
> **Propriedade & Governança:** Vinícius Tavares de Miranda (**Zwei Coorporações LTDA**) — Motor precursor do *Cofre Fiscal Ninja* integrado ao `Zwei BPO Copilot`.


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
git clone https://github.com/ZweiSpy/Pesquisa_Avancada.git

# Entre na pasta do projeto
cd Pesquisa_Avancada

# Crie o ambiente virtual (Recomendado)
python -m venv venv

# Ative o ambiente virtual (Windows)
.\venv\Scripts\activate
```

### 2. Instalando as Dependências
Com o ambiente ativado, instale as bibliotecas necessárias:

```
pip install PyMuPDF pandas openpyxl
```
### 3. Rodando a Aplicação
```
python ZBot_Pesquisa_Inicial.py
```
## 📦 Como Compilar para Executável (.exe)
### 1. Para distribuir o ZBot para computadores que não possuem o Python instalado, você pode gerar um executável standalone.
```
#Instale o PyInstaller no seu ambiente virtual:

pip install pyinstaller
```
### 2. Rode o comando de compilação:
```
pyinstaller --onefile --noconsole ZBot_Pesquisa_Inicial.py
```


>[!Note]
O executável final será gerado dentro da pasta dist. O parâmetro --noconsole garante que a aplicação abra diretamente na interface gráfica, sem exibir o terminal do Windows no fundo. O primeiro carregamento do .exe pode levar alguns segundos enquanto o sistema descompacta as bibliotecas pesadas (como o Pandas). `



## 💡 Casos de Uso Comuns
* **Auditoria Fiscal:** Buscar um CNPJ específico (12.345.678/0001-90) em uma pasta com milhares de XMLs e PDFs de notas fiscais sem identificação no nome.

* **Gestão Financeira:** Encontrar recibos ou comprovantes cruzando o nome do fornecedor e o ano (Exemplo na busca: Nome do Fornecedor, 2025 com a regra E ativada).
