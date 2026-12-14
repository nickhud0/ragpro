import os
import re
import fitz

def limpar_texto(texto: str) -> str:
    """remove sujeiras comuns de PDFs que atrapalham o RAG."""
    # Junta palavras que foram quebradas com hifen no final da linha
    texto = re.sub(r'(\w+)-\n(\w+)', r'\1\2', texto)
    # Substitui múltiplas quebras de linha e espaços por um único espaço
    texto = re.sub(r'\s+', ' ', texto)
    return texto.strip()

def extrair_pdfs(pasta_pdfs: str) -> list[dict]:
    """Lê todos os PDFs de uma pasta e retorna uma lista de páginas limpas com metadados."""
    documentos = []

    for nome_arquivo in os.listdir(pasta_pdfs):
        if not nome_arquivo.lower().endswith(".pdf"):
            continue

        caminho_completo = os.path.join(pasta_pdfs, nome_arquivo)
        print(f"Lendo: {nome_arquivo}...")

        with fitz.open(caminho_completo) as pdf:
            for numero_pagina, pagina in enumerate(pdf, start=1):
                texto_bruto = pagina.get_text("text")
                texto_limpo = limpar_texto(texto_bruto)

                # Ignora páginas em branco ou que só tenham imagens sem texto
                if texto_limpo:
                    documentos.append({
                        "arquivo": nome_arquivo,
                        "pagina": numero_pagina,
                        "conteudo": texto_limpo
                    })

    return documentos

if __name__ == "__main__":
    pasta = "data"
    paginas_extraidas = extrair_pdfs(pasta)
    
    print(f"\nTotal de páginas com texto extraídas: {len(paginas_extraidas)}")
    
    if paginas_extraidas:
        print("\n--- Exemplo da primeira página extraída ---")
        print(f"Fonte: {paginas_extraidas[0]['arquivo']} | Página: {paginas_extraidas[0]['pagina']}")
        print(f"Trecho: {paginas_extraidas[0]['conteudo'][:300]}...")