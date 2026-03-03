"""
Script para adicionar imagens gratuitas profissionais ao site
Usando URLs de imagens de alta qualidade do Unsplash
"""

import requests
import os

# Imagens gratuitas profissionais de alta qualidade
# Todas as imagens são do Unsplash (licença gratuita)
imagens_complementares = {
    # Imagens para seção de serviços/terapias
    "terapia-individual.jpg": "https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?w=800&q=80",  # Mulher em sessão de terapia
    "terapia-casal.jpg": "https://images.unsplash.com/photo-1516589178581-6cd7833ae3b2?w=800&q=80",  # Casal em terapia
    "terapia-online.jpg": "https://images.unsplash.com/photo-1588196749597-9ff075ee6b5b?w=800&q=80",  # Videochamada/online
    
    # Imagens para seção de bem-estar
    "bem-estar-1.jpg": "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800&q=80",  # Meditação/relaxamento
    "bem-estar-2.jpg": "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=800&q=80",  # Natureza/paz
    
    # Imagens para depoimentos/background
    "background-suave.jpg": "https://images.unsplash.com/photo-1557683316-973673baf926?w=1920&q=80",  # Fundo abstrato suave
    
    # Imagens para seção de acolhimento
    "acolhimento.jpg": "https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?w=800&q=80",  # Ambiente acolhedor
    
    # Ícones/ilustrações
    "mental-health.jpg": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=800&q=80",  # Saúde mental
}

def criar_pasta_imagens():
    """Cria a pasta 'images' se não existir"""
    pasta = "images"
    if not os.path.exists(pasta):
        os.makedirs(pasta)
        print(f"✓ Pasta '{pasta}' criada")
    else:
        print(f"✓ Pasta '{pasta}' já existe")
    return pasta

def baixar_imagem(url, caminho_destino):
    """Baixa uma imagem da URL e salva no caminho especificado"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        }
        
        response = requests.get(url, headers=headers, timeout=30, allow_redirects=True)
        response.raise_for_status()
        
        with open(caminho_destino, 'wb') as f:
            f.write(response.content)
        
        tamanho = len(response.content) / 1024
        return True, tamanho
    
    except Exception as e:
        return False, str(e)

def main():
    """Função principal"""
    print("=" * 70)
    print("DOWNLOAD DE IMAGENS COMPLEMENTARES - Unsplash (Gratuitas)")
    print("=" * 70)
    print()
    
    pasta_destino = criar_pasta_imagens()
    print()
    
    total = len(imagens_complementares)
    sucesso = 0
    falhas = 0
    tamanho_total = 0
    
    print(f"Iniciando download de {total} imagens profissionais...\n")
    
    for index, (nome_arquivo, url) in enumerate(imagens_complementares.items(), 1):
        caminho_completo = os.path.join(pasta_destino, nome_arquivo)
        
        # Pular se já existe
        if os.path.exists(caminho_completo):
            print(f"[{index}/{total}] {nome_arquivo}... ⏭️ JÁ EXISTE")
            sucesso += 1
            continue
        
        print(f"[{index}/{total}] Baixando: {nome_arquivo}...", end=" ")
        
        resultado, info = baixar_imagem(url, caminho_completo)
        
        if resultado:
            tamanho_total += info
            sucesso += 1
            print(f"✓ OK ({info:.1f} KB)")
        else:
            falhas += 1
            print(f"✗ ERRO: {info}")
    
    print()
    print("=" * 70)
    print("RESUMO DO DOWNLOAD")
    print("=" * 70)
    print(f"Total de imagens: {total}")
    print(f"✓ Sucesso: {sucesso}")
    print(f"✗ Falhas: {falhas}")
    print(f"📦 Tamanho total: {tamanho_total / 1024:.2f} MB")
    print(f"📁 Pasta: {os.path.abspath(pasta_destino)}")
    print("=" * 70)
    
    if sucesso == total:
        print("\n🎉 TODAS AS IMAGENS FORAM BAIXADAS COM SUCESSO! 🎉")
        print("\n✅ Imagens adicionadas:")
        print("   • Terapia Individual")
        print("   • Terapia de Casal")
        print("   • Terapia Online")
        print("   • Bem-estar e Relaxamento")
        print("   • Backgrounds profissionais")
    elif sucesso > 0:
        print(f"\n⚠️ {sucesso} imagens baixadas, mas {falhas} falharam.")
    else:
        print("\n❌ Nenhuma imagem foi baixada.")
        print("   Verifique sua conexão com a internet.")
    
    print("\n📝 PRÓXIMO PASSO:")
    print("   Salve a foto da doutora como: images/psicologa-erica.jpg")
    print("   (Veja o arquivo ADICIONAR_FOTO_DOUTORA.md)")
    print()

if __name__ == "__main__":
    main()
