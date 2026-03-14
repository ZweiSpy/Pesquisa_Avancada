from pathlib import Path
import xml.etree.ElementTree as ET
import fitz  # Lembre-se: fitz é o PyMuPDF!
import pandas as pd
import warnings 
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import re



# Silencia os avisos chatos do openpyxl
warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')

def mapear_arquivos(diretorio_alvo):
    """
    Varre o diretório e subdiretórios retornando uma lista de objetos Path dos arquivos.
    """
    caminho = Path(diretorio_alvo)
    
    # Validação básica para evitar que o código quebre logo de cara
    if not caminho.exists() or not caminho.is_dir():
        print(f"Erro: O diretório '{diretorio_alvo}' não existe ou não é uma pasta válida.")
        return []

    print(f"Mapeando o diretório: {caminho} ...")
    
    # O método .rglob('*') é a mágica aqui. Ele busca recursivamente (o 'r' inicial) 
    # por qualquer coisa ('*'). O .is_file() filtra para ignorar as pastas em si.
    lista_arquivos = [arquivo for arquivo in caminho.rglob('*') if arquivo.is_file()]
    
    return lista_arquivos

# ==========================================
# ÁREA DE TESTE ISOLADO
# ==========================================
#if __name__ == "__main__":
    # Coloque o caminho de uma pasta sua que tenha alguns arquivos misturados.
    # O 'r' antes das aspas é para o Python entender a string como "raw" e 
    # não dar erro com as barras invertidas (\) do Windows.
    pasta_teste = r"C:\Users\Micro\Documents" 
    
    arquivos_encontrados = mapear_arquivos(pasta_teste)
    
    print(f"\nTotal de arquivos encontrados: {len(arquivos_encontrados)}")
    
    # Vamos imprimir os 5 primeiros só para você ver o poder do objeto Path
    print("-" * 40)
    for arq in arquivos_encontrados[:5]:
        print(f"Nome completo: {arq.name}")
        print(f"Apenas o nome: {arq.stem}")
        print(f"Extensão:      {arq.suffix}")
        print(f"Caminho absoluto: {arq.resolve()}")
        print("-" * 40)
def ler_txt(caminho_arquivo):
    """Abre e lê um arquivo TXT."""
    try:
        # Usamos utf-8, mas se der erro de caractere, o errors='ignore' evita que o bot trave
        with open(caminho_arquivo, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception as e:
        print(f"Erro ao ler TXT {caminho_arquivo.name}: {e}")
        return ""

def ler_xml(caminho_arquivo):
    """Navega pelas tags do XML e extrai apenas o texto útil."""
    try:
        tree = ET.parse(caminho_arquivo)
        root = tree.getroot()
        
        textos_extraidos = []
        # O .iter() varre todas as tags do XML, não importa o nível de aninhamento
        for elemento in root.iter():
            # Se a tag tiver um texto e não for apenas espaço em branco...
            if elemento.text and elemento.text.strip():
                textos_extraidos.append(elemento.text.strip())
        
        # Junta todos os pedaços de texto com um espaço entre eles
        return " ".join(textos_extraidos)
    
    except Exception as e:
        print(f"Erro ao ler XML {caminho_arquivo.name}: {e}")
        return ""

def ler_pdf(caminho_arquivo):
    """
    Abre o PDF, percorre todas as páginas e extrai o texto.
    """
    texto_extraido = []
    try:
        # Abre o documento PDF
        documento = fitz.open(caminho_arquivo)
        
        # Faz um loop por todas as páginas do arquivo
        for pagina in documento:
            # Extrai o texto da página atual e adiciona à nossa lista
            texto_extraido.append(pagina.get_text())
            
        # Fecha o documento para liberar a memória do computador
        documento.close()
        
        # Junta o texto de todas as páginas com uma quebra de linha entre elas
        return "\n".join(texto_extraido)
        
    except Exception as e:
        print(f"Erro ao ler PDF {caminho_arquivo.name}: {e}")
        return ""


    
def ler_xlsx(caminho_arquivo):
    """
    Abre o Excel, percorre todas as abas e converte os dados da tabela em texto puro.
    """
    try:
        # O pulo do gato: sheet_name=None faz o pandas carregar TODAS as abas do arquivo de uma vez
        # Ele retorna um dicionário onde a chave é o nome da aba e o valor é o DataFrame (a tabela)
        arquivo_excel = pd.read_excel(caminho_arquivo, sheet_name=None, engine='openpyxl')
        
        textos_extraidos = []
        
        # Percorre cada aba encontrada no arquivo
        for nome_aba, dataframe in arquivo_excel.items():
            # Converte a tabela inteira (DataFrame) em uma grande string (texto)
            # index=False esconde o número das linhas, e na_rep='' troca células vazias por nada
            texto_da_aba = dataframe.to_string(index=False, na_rep='')
            textos_extraidos.append(texto_da_aba)
            
        # Junta o texto de todas as abas separando-as com quebras de linha
        return "\n".join(textos_extraidos)
        
    except Exception as e:
        print(f"Erro ao ler XLSX {caminho_arquivo.name}: {e}")
        return ""

def extrair_texto(caminho_arquivo):
    """
    Roteador: recebe o objeto Path, verifica a extensão e chama a função correta.
    """
    extensao = caminho_arquivo.suffix.lower()
    
    if extensao == '.txt':
        return ler_txt(caminho_arquivo)
    elif extensao == '.xml':
        return ler_xml(caminho_arquivo)
    elif extensao == '.pdf':
        return ler_pdf(caminho_arquivo)
    elif extensao in ['.xlsx', '.xls']: # Adicionamos suporte ao Excel aqui!
        return ler_xlsx(caminho_arquivo)
    else:
        return ""
    
#def investigar_arquivo(caminho_arquivo, termo_procurado):
    """
    Verifica se o termo procurado está no nome do arquivo ou no seu conteúdo.
    Retorna um dicionário com o resultado ou None se não encontrar.
    """
    # Padroniza a busca para minúsculas
    termo = termo_procurado.lower()
    
    # 1. Busca rápida: Olha primeiro para o nome do arquivo
    if termo in caminho_arquivo.name.lower():
        return {
            "arquivo": caminho_arquivo.name,
            "caminho": str(caminho_arquivo.resolve()),
            "encontrado_em": "Nome do Arquivo"
        }
        
    # 2. Busca profunda: Se não está no nome, extrai o texto e procura lá dentro
    # Chama o nosso "roteador" que decide se abre como PDF, Excel, XML, etc.
    conteudo_extraido = extrair_texto(caminho_arquivo)
    
    if termo in conteudo_extraido.lower():
        return {
            "arquivo": caminho_arquivo.name,
            "caminho": str(caminho_arquivo.resolve()),
            "encontrado_em": "Conteúdo Interno"
        }
    # ==========================================
    # 3. O PULO DO GATO: BUSCA LIMPA (Ideal para CNPJ/CPF)
    # ==========================================
    # Remove espaços (\s), pontos (\.), traços (\-) e barras (\/)
    termo_limpo = re.sub(r'[\s.\-\/]+', '', termo)
    conteudo_limpo = re.sub(r'[\s.\-\/]+', '', conteudo_extraido)
    
    # Só faz essa busca se sobrou alguma coisa no termo limpo
    if termo_limpo and (termo_limpo in conteudo_limpo):
        return {
            "arquivo": caminho_arquivo.name,
            "caminho": str(caminho_arquivo.resolve()),
            "encontrado_em": "Conteúdo Interno (Formatado/CNPJ)"
        }
        
    # Se não achou de jeito nenhum, retorna vazio
    return None
        
    
# ==========================================
# ÁREA DE TESTE ISOLADO (MÓDULO 2)
# ==========================================
#if __name__ == "__main__":
    # Crie um arquivo .txt e um .xml de teste na sua máquina para validar
    # e substitua os caminhos abaixo:
    
    arquivo_teste_txt = Path(r"C:\Users\Micro\Downloads\Frases.txt")
    arquivo_teste_xml = Path(r"C:\Users\Micro\Downloads\35251102855701000138550010000343791674313888.xml")
    
    print("--- Testando Leitura de TXT ---")
    if arquivo_teste_txt.exists():
        conteudo_txt = extrair_texto(arquivo_teste_txt)
        print(conteudo_txt[:200]) # Imprime só os 200 primeiros caracteres para não poluir o terminal
    else:
        print("Arquivo TXT não encontrado para teste.")
        
    print("\n--- Testando Leitura de XML ---")
    if arquivo_teste_xml.exists():
        conteudo_xml = extrair_texto(arquivo_teste_xml)
        print(conteudo_xml[:200])
    else:
        print("Arquivo XML não encontrado para teste.")

# ==========================================
# ÁREA DE TESTE ISOLADO (MÓDULO 3)
# ==========================================
#if __name__ == "__main__":
    # Teste prático do PDF
    # Pegue um PDF qualquer (um boleto, um contrato ou comprovante) para testar
    arquivo_teste_pdf = Path(r"C:\Users\Micro\Downloads\relatorio-consolidado-mensal-2025-dezembro.pdf")
    
    print("\n--- Testando Leitura de PDF ---")
    if arquivo_teste_pdf.exists():
        conteudo_pdf = extrair_texto(arquivo_teste_pdf)
        # Vamos imprimir os 500 primeiros caracteres para ver como a formatação vem
        print(conteudo_pdf[:500])
    else:
        print("Arquivo PDF não encontrado para teste.")

# ==========================================
# ÁREA DE TESTE ISOLADO (MÓDULO 4)
# ==========================================
#if __name__ == "__main__":
    # Crie ou pegue uma planilha Excel qualquer com alguns dados de teste
    arquivo_teste_xlsx = Path(r"C:\Users\Micro\Downloads\visao_contas_a_pagar (1).xlsx")
    
    print("\n--- Testando Leitura de Excel ---")
    if arquivo_teste_xlsx.exists():
        conteudo_xlsx = extrair_texto(arquivo_teste_xlsx)
        print("Dados extraídos do Excel:")
        print(conteudo_xlsx[:500]) # Mostra os primeiros 500 caracteres
    else:
        print("Arquivo Excel não encontrado para teste.")

# ==========================================
# O MOTOR PRINCIPAL (JUNTANDO TUDO)
# ==========================================
#if __name__ == "__main__":
    # 1. Defina a pasta onde estão os arquivos misturados (PDFs, Excel, XML...)
    pasta_alvo = Path(r"C:\Users\Micro\Downloads")
    
    # 2. O que você quer achar? (Pode ser um CNPJ, nome de fornecedor, código de referência)
    termo_busca = "BBAS3" 
    
    print(f"Iniciando varredura na pasta: {pasta_alvo}")
    print(f"Procurando por: '{termo_busca}'...\n")
    
    # Aciona o Explorador
    lista_de_arquivos = mapear_arquivos(pasta_alvo)
    
    resultados_encontrados = []
    
    # Passa cada arquivo pelo Detetive
    for arquivo in lista_de_arquivos:
        resultado = investigar_arquivo(arquivo, termo_busca)
        
        # Se o detetive retornou algo (não é None), guardamos na lista
        if resultado:
            resultados_encontrados.append(resultado)
            print(f"[ACHOU!] {arquivo.name} (em: {resultado['encontrado_em']})")

    # Resumo Final
    print("-" * 50)
    print(f"Busca concluída! {len(resultados_encontrados)} arquivos encontrados.")

    # ==========================================
    # GERAÇÃO DO RELATÓRIO EXCEL
    # ==========================================
    print("-" * 50)
    print(f"Busca concluída! {len(resultados_encontrados)} arquivos encontrados.")
    
    # Só gera o Excel se tiver encontrado alguma coisa
    if resultados_encontrados:
        print("Gerando planilha de resultados...")
        
        # Transforma a nossa lista de resultados em um DataFrame (a tabela do Pandas)
        df_resultados = pd.DataFrame(resultados_encontrados)
        
        # Opcional: Renomear as colunas para o Excel ficar mais bonito
        df_resultados.rename(columns={
            'arquivo': 'Nome do Arquivo',
            'caminho': 'Caminho Completo',
            'encontrado_em': 'Onde foi encontrado'
        }, inplace=True)
        
        # Cria um nome dinâmico para o arquivo de saída
        nome_arquivo_saida = f"Relatorio_Busca_{termo_busca}.xlsx"
        
        # Exporta para Excel. O index=False evita que o Pandas crie uma coluna extra com a numeração das linhas
        df_resultados.to_excel(nome_arquivo_saida, index=False, engine='openpyxl')
        
        print(f"Sucesso! Relatório salvo no seu projeto como: '{nome_arquivo_saida}'")
    else:
        print("Nenhum arquivo gerado, pois o termo não foi encontrado.")

#def investigar_arquivo(caminho_arquivo, termo_procurado):
    """
    Verifica se o termo está no nome ou no conteúdo.
    Usa um fallback sem pontuação/espaços para achar CNPJs teimosos.
    """
    termo = termo_procurado.lower()
    
    # 1. Busca rápida no nome
    if termo in caminho_arquivo.name.lower():
        return {
            "arquivo": caminho_arquivo.name,
            "caminho": str(caminho_arquivo.resolve()),
            "encontrado_em": "Nome do Arquivo"
        }
        
    # Extrai o conteúdo para a busca profunda
    conteudo_extraido = extrair_texto(caminho_arquivo).lower()
    
    # 2. Busca Exata no Conteúdo Interno
    if termo in conteudo_extraido:
        return {
            "arquivo": caminho_arquivo.name,
            "caminho": str(caminho_arquivo.resolve()),
            "encontrado_em": "Conteúdo Interno"
        }
        
    # ==========================================
    # 3. O PULO DO GATO: BUSCA LIMPA (Ideal para CNPJ/CPF)
    # ==========================================
    # Remove espaços (\s), pontos (\.), traços (\-) e barras (\/)
    termo_limpo = re.sub(r'[\s.\-\/]+', '', termo)
    conteudo_limpo = re.sub(r'[\s.\-\/]+', '', conteudo_extraido)
    
    # Só faz essa busca se sobrou alguma coisa no termo limpo
    if termo_limpo and (termo_limpo in conteudo_limpo):
        return {
            "arquivo": caminho_arquivo.name,
            "caminho": str(caminho_arquivo.resolve()),
            "encontrado_em": "Conteúdo Interno (Formatado)"
        }
        
    # Se não achou de jeito nenhum, retorna vazio
    return None

def investigar_arquivo(caminho_arquivo, texto_busca, regra_logica):
    """
    Busca múltiplos termos separados por vírgula.
    regra_logica pode ser "E" (todos) ou "OU" (qualquer um).
    """
    # Divide o texto pela vírgula e limpa os espaços em volta de cada palavra
    termos = [t.strip().lower() for t in texto_busca.split(',')]
    
    # Extrai o conteúdo apenas uma vez por arquivo para economizar memória
    conteudo_extraido = extrair_texto(caminho_arquivo).lower()
    conteudo_limpo = re.sub(r'[\s.\-\/]+', '', conteudo_extraido)
    nome_arquivo = caminho_arquivo.name.lower()
    
    termos_encontrados = []

    # O detetive procura cada termo individualmente
    for termo in termos:
        termo_limpo = re.sub(r'[\s.\-\/]+', '', termo)
        
        # Verifica se achou no nome, no conteúdo normal ou no conteúdo "ninja" (sem pontuação)
        if (termo in nome_arquivo) or (termo in conteudo_extraido) or (termo_limpo and termo_limpo in conteudo_limpo):
            termos_encontrados.append(termo)

    # ==========================================
    # AVALIAÇÃO DA LÓGICA (E / OU)
    # ==========================================
    if regra_logica == "E":
        # Se escolheu "E", a quantidade de termos achados tem que ser igual a quantidade pesquisada
        if len(termos_encontrados) == len(termos) and len(termos) > 0:
            return {
                "arquivo": caminho_arquivo.name,
                "caminho": str(caminho_arquivo.resolve()),
                "encontrado_em": f"Conteúdo (Achou todos: {', '.join(termos_encontrados)})"
            }
            
    elif regra_logica == "OU":
        # Se escolheu "OU", basta ter achado pelo menos 1
        if len(termos_encontrados) > 0:
             return {
                "arquivo": caminho_arquivo.name,
                "caminho": str(caminho_arquivo.resolve()),
                "encontrado_em": f"Conteúdo (Achou: {', '.join(termos_encontrados)})"
            }

    # Se não atendeu à regra, descarta o arquivo
    return None

# ==========================================
# INTERFACE GRÁFICA (TKINTER)
# ==========================================
class ZBotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ZBot Pesquisa Avançada - Projeto Arquiteto - V1.0")
        self.root.geometry("800x600")
        
       # --- Frame Superior (Inputs) ---
        frame_inputs = tk.Frame(root, padx=20, pady=20)
        frame_inputs.pack(fill=tk.X)
        
        # Seleção de Pasta
        tk.Label(frame_inputs, text="Pasta Alvo:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=5)
        self.entry_pasta = tk.Entry(frame_inputs, width=60)
        self.entry_pasta.grid(row=0, column=1, padx=10, pady=5)
        self.entry_pasta.insert(0, r"C:\Users\Micro\Downloads") 
        tk.Button(frame_inputs, text="Procurar...", command=self.selecionar_pasta).grid(row=0, column=2, pady=5)
        
        # Termo de Busca
        tk.Label(frame_inputs, text="Termos (separados por vírgula):", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=5)
        self.entry_termo = tk.Entry(frame_inputs, width=60)
        self.entry_termo.grid(row=1, column=1, padx=10, pady=5)
        
        # Lógica de Busca (E / OU) - A NOVIDADE AQUI!
        frame_opcoes = tk.Frame(frame_inputs)
        frame_opcoes.grid(row=2, column=1, sticky="w", pady=5)
        
        self.var_logica = tk.StringVar(value="OU") # Padrão será "OU"
        tk.Radiobutton(frame_opcoes, text="Qualquer termo (OU)", variable=self.var_logica, value="OU").pack(side=tk.LEFT, padx=10)
        tk.Radiobutton(frame_opcoes, text="Todos os termos (E)", variable=self.var_logica, value="E").pack(side=tk.LEFT)
        
        # Botão Iniciar (agora na linha 3)
        self.btn_buscar = tk.Button(frame_inputs, text="Iniciar Pesquisa", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), command=self.iniciar_thread_busca)
        self.btn_buscar.grid(row=3, column=1, pady=15, sticky="ew")
        
        # --- Frame Inferior (Resultados) ---
        frame_resultados = tk.Frame(root, padx=20, pady=10)
        frame_resultados.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(frame_resultados, text="Resultados da Busca:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        # Área de Texto com Scrollbar
        scrollbar = tk.Scrollbar(frame_resultados)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.txt_log = tk.Text(frame_resultados, yscrollcommand=scrollbar.set, font=("Consolas", 10), bg="#1e1e1e", fg="#d4d4d4")
        self.txt_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.txt_log.yview)
        
        # Configurando a "tag" que fará o texto virar um link clicável
        self.txt_log.tag_config("link", foreground="#569cd6", underline=True)
        self.txt_log.tag_bind("link", "<Enter>", lambda e: self.txt_log.config(cursor="hand2"))
        self.txt_log.tag_bind("link", "<Leave>", lambda e: self.txt_log.config(cursor=""))

    def selecionar_pasta(self):
        pasta = filedialog.askdirectory()
        if pasta:
            self.entry_pasta.delete(0, tk.END)
            self.entry_pasta.insert(0, pasta)

    def log(self, mensagem, tag=None, caminho_arquivo=None):
        """Escreve na área de texto e rola para o final. Cria links únicos e clicáveis."""
        self.txt_log.config(state=tk.NORMAL) # Habilita edição
        
        if tag == "link" and caminho_arquivo:
            # A MÁGICA DA CORREÇÃO AQUI:
            # Criamos um contador para gerar um ID único para cada arquivo encontrado
            if not hasattr(self, 'contador_links'):
                self.contador_links = 0
            self.contador_links += 1
            
            # Criamos uma tag invisível exclusiva para esse arquivo. Ex: "clique_1"
            tag_unica = f"clique_{self.contador_links}"
            
            # Inserimos o texto aplicando DUAS tags: 
            # 1. "link" (que já configuramos para ficar azulzinho)
            # 2. tag_unica (que vamos usar para o clique isolado)
            self.txt_log.insert(tk.END, mensagem, ("link", tag_unica))
            
            # Amarramos o comando de abrir APENAS à tag exclusiva deste arquivo!
            self.txt_log.tag_bind(tag_unica, "<Button-1>", lambda e, path=caminho_arquivo: os.startfile(path))
        else:
            self.txt_log.insert(tk.END, mensagem)
            
        self.txt_log.insert(tk.END, "\n")
        self.txt_log.see(tk.END) # Auto-scroll
        self.txt_log.config(state=tk.DISABLED) # Trava edição para o usuário

   def iniciar_thread_busca(self):
        pasta = self.entry_pasta.get()
        termo = self.entry_termo.get()
        regra = self.var_logica.get() # <--- Captura a regra (E ou OU)
        
        if not pasta or not termo:
            messagebox.showwarning("Atenção", "Preencha a pasta e o termo de busca.")
            return
            
        self.txt_log.config(state=tk.NORMAL)
        self.txt_log.delete(1.0, tk.END)
        self.txt_log.config(state=tk.DISABLED)
        self.btn_buscar.config(state=tk.DISABLED, text="Buscando...")
        
        # Passa a regra para a thread
        thread = threading.Thread(target=self.executar_busca, args=(pasta, termo, regra))
        thread.start()

   def executar_busca(self, pasta_alvo, termos_busca, regra_logica): # <--- Recebe a regra aqui
        caminho = Path(pasta_alvo)
        self.log(f"[*] Mapeando o diretório: {caminho} ...")
        
        lista_de_arquivos = mapear_arquivos(caminho)
        resultados_encontrados = 0 
        
        self.log(f"[*] {len(lista_de_arquivos)} arquivos encontrados. Iniciando varredura por: '{termos_busca}' (Regra: {regra_logica})...\n")
        
        for arquivo in lista_de_arquivos:
            # Passa a regra para o detetive
            resultado = investigar_arquivo(arquivo, termos_busca, regra_logica)
            
            if resultado:
                # ... (o resto do seu código de imprimir os links continua exatamente igual aqui) ...
                resultados_encontrados += 1
                self.log(f"[ACHOU!] {arquivo.name} (em: {resultado['encontrado_em']})")
                self.log(f"  ↳ Abrir arquivo: ", tag=None)
                self.log(f"{resultado['caminho']}", tag="link", caminho_arquivo=resultado['caminho'])
                self.log("-" * 40)

        self.log(f"\n[*] Busca concluída! {resultados_encontrados} arquivos encontrados.")
        self.btn_buscar.config(state=tk.NORMAL, text="Iniciar Pesquisa")

if __name__ == "__main__":
    janela_principal = tk.Tk()
    app = ZBotApp(janela_principal)
    janela_principal.mainloop()