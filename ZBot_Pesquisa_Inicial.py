from pathlib import Path
import xml.etree.ElementTree as ET
import fitz  # Lembre-se: fitz é o PyMuPDF!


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

def extrair_texto(caminho_arquivo):
    """
    Roteador: recebe o objeto Path, verifica a extensão e chama a função correta.
    """
    extensao = caminho_arquivo.suffix.lower() # Garante que '.TXT' e '.txt' sejam tratados iguais
    
    if extensao == '.txt':
        return ler_txt(caminho_arquivo)
    elif extensao == '.xml':
        return ler_xml(caminho_arquivo)
    else:
        # Futuramente, colocaremos o leitor de PDF aqui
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
    else:
        return ""
    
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
if __name__ == "__main__":
    # Teste prático do PDF
    # Pegue um PDF qualquer (um boleto, um contrato ou comprovante) para testar
    arquivo_teste_pdf = Path(r"C:\Caminho\Para\teste.pdf")
    
    print("\n--- Testando Leitura de PDF ---")
    if arquivo_teste_pdf.exists():
        conteudo_pdf = extrair_texto(arquivo_teste_pdf)
        # Vamos imprimir os 500 primeiros caracteres para ver como a formatação vem
        print(conteudo_pdf[:500])
    else:
        print("Arquivo PDF não encontrado para teste.")