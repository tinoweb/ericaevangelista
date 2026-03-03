"""
Script para baixar as imagens específicas do site da Érica Evangelista
URLs fornecidas diretamente pelo usuário
"""

import requests
import os

# URLs das imagens fornecidas
imagens = {
    "clinica-foto-1.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0STuoDgn5yipAVpNqTwhvvfA2GmTyoyrZ7DqcbKmPBXCEJyDbQKypBfZgnLRpJtoQ0XAbIuHweYnTvumRMk0rtEVfA5bOHatildFHjLllkDwQHbtiY-5Ryu76rAV7-ZKittA04Bx4KOWDMVZeKaJ61n9sTYQCXhK2fQ91yQrLgbNnUjgxinmi4NWp9PDFlRacxls497ISNEg0W9sn0Ja5LkBpyPijKcXP9ETfqs=w1280",
    "clinica-foto-2.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0SRC3iirO7gIGNOCPCELM80tFPUMLCm7akMWX6BDeX_NWISgsWWYjDBVjgpxzmCJkTgNtJunqeQ1LWS935bePLL_NcTmXq9R27ZVAf4knyL_5FAVb8_FXezpP8IW2mWGlS4dVdfNYJVVBtpo1wsTXY2t2ix3SbqBq03UGp3TrkQhPRfRZj1J9Ndca73ncJu2PVJgYe2GDZ5hTwDta60MU-Twzr4Pk20f_H4B=w1280",
    "clinica-foto-3.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0SRwIt-EI4R6cVFeLdK2S5ydpbcxq-j4STok-RXCX0o7-q_Ch8GBcZdbniE-SD0gBLSBQvqMzAELz5IfE7WU291S05pI1aw5qsfSmf9tf0g5hAx1RPXh-tmS7KjRrijkCqYkbV4lRYPuGEr1_Ol9cC4vWUj9eY-JuySg1wqYxoNdjsDeUb6HZNG6NQ5_xSWdzdZLMCbn3snFSlr1P__XDbCP6lEpcy9sGSYjXN4=w1280",
    "clinica-foto-4.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0SQF1_X6vd61u8leAxz9K1258y1KQREPr5S7SjnXpEUiNMFmJ5WT3Yx8inrd7Jav93PDba-KUvhRkcU18pgOM7v-E1ge9IUAsA3ejmaI8OicGvShy-YogjsHjEYY3wi2l9xWwNZtO8QTSBz7ZzHAG2PvAzX8Nr8Hj-NdIx2gJSr5kKnoSP7vKknNroqF5nfChx_Rpj71bu1ROrB35UeJ_7WwJJPYOqXnuqqTG3A=w1280",
    "consultorio-1.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0SSNfD1lnxKooh3U7HSAnWPKJdDEmQ3mTnKGNnzSE8vS9xc0f6WDeJsV-aFSwL_FvN9_OlL2tOUQxRShB4RAwueFTbOuOk2xIZhBJkdhkLwg0HVreQ9QHdjBxkU1scKMPdDP16_GgX9GWUHCUL4Gmm_SNosMQ-891Q61HeODmewLIn76o3gmuI6v0gO3Pv7yT3ajomUXjUyk3Cyqcqrmc9pmnykcAxmbxiGE=w1280",
    "consultorio-2.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0SRpT9PJkrE6MfCoip-4YERwvZwhDi4yFIsVFDI46YpVvU3Eoi2y8KlMR2M0vO4hpbAJCUksjynprdoHyF8RqTG7BMMqyUKh0lyH2Qz5FCxsM7-UZ9bBwi4r5IIEFEaXAHBsIxmMhAYmZ4q5XxTEcAZ919eRw_LWd8H51HKrjJRJa1NsAP7xoNGLgWsSf90c-MIv9M1mcwVkbwPmT9X8hq4LIU_pkYQtZbPw=w1280",
    "consultorio-3.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0STEkBEjJppeHe49Hy1AnUOaUUDtnnm2b1Gzlw6397hUuM6ITVCrT5KK7qVeCyB9wYYFOTO8u5Evp_WXnkhKWdfd9D7S0mq7xqtr6h6fJxzRO6t59rZ4LgYdALTF14gw_st4tuj3GDkuZW1Nuz-eoHys2z78Ph_XYVRt4r_BRb-K2KtyvKwxWZv2qauh-QPKArVWtpE0iZN07j8yLy0pQdrb1Xeed7sOa_et=w1280",
    "consultorio-4.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0STk7toZv_gD26rAQ-dOu5OYo53bFNtev2kTWfhSp4nf_B1LgqNeBckH-V10OuDw49uYXB6S7FfHbc3eK5kwz9QbQJ8kxa-lTKvCUqsTcNn_zxIFyley76UpdLvlfRKijWwDPNXb4DDH3g-gwI54CjJiskNGpcRD53cqVwzM83o0V2x4g8Hlm_QdZPChklRzNiUDfvlWYY70I_taatAZ5WsTlRLr8ziZvrY6n58=w1280",
    "psicologa-erica.jpg": "https://lh3.googleusercontent.com/sitesv/APaQ0SRhMBu5nArmtkKnN3zCwbops_i1jysQt2pRe2I4yB9cCUQk6WJuMzohV1XfR_bkYNtHF-NZfVf6UU3RcxbQPvXwAYb4x-mT88djAbRR-JWVh69WQgJGK7qu9ioTFeOhEJi768Q73MygZClEf9lPW-B7vsHfMNmjS9PhwbSvaO_IvdgOJOjO389F_Q0=w16383",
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
            'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
            'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'Referer': 'https://www.ericaevangelista.com/',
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
    print("DOWNLOAD DE IMAGENS - Site Érica Evangelista")
    print("=" * 70)
    print()
    
    pasta_destino = criar_pasta_imagens()
    print()
    
    total = len(imagens)
    sucesso = 0
    falhas = 0
    tamanho_total = 0
    
    print(f"Iniciando download de {total} imagens...\n")
    
    for index, (nome_arquivo, url) in enumerate(imagens.items(), 1):
        caminho_completo = os.path.join(pasta_destino, nome_arquivo)
        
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
        print("\n✅ Próximos passos:")
        print("   1. Abra o site: index.html")
        print("   2. Verifique se as imagens aparecem")
        print("   3. Teste em todas as páginas")
    elif sucesso > 0:
        print(f"\n⚠️ {sucesso} imagens baixadas, mas {falhas} falharam.")
        print("   Tente executar o script novamente.")
    else:
        print("\n❌ Nenhuma imagem foi baixada.")
        print("   As imagens podem estar protegidas pelo Google.")
        print("   Tente baixar manualmente pelo navegador.")
    
    print()

if __name__ == "__main__":
    main()
