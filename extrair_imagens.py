"""
Script para extrair todas as imagens do site https://www.ericaevangelista.com/local
e salvar localmente para uso no novo site.
"""

import requests
import os
from urllib.parse import urlparse, unquote
import re

# URLs das imagens encontradas no HTML do site
imagens = [
    # Imagem do header/hero
    "https://lh3.googleusercontent.com/sitesv/APaQ0SQ7lMApxL0uR-O2HR2njf6QaEngWjbqzcifIVBnoz5amWhiBV6c_9AMDctkMl3IkTvKv2ZNTaTj3b5dTXffowUl3rS0JRjMCgGg9cwyim9caI9zlLLAe3k70ri_Dc-eTgksLFgxPOiSqrnyD0d-rx7eUQEg3V-_xFIRCPJxMwoRFqPmrmqp_8AylcE=w16383",
    
    # Imagens da galeria principal (4 imagens)
    "https://lh3.googleusercontent.com/sitesv/APaQ0STuoDgn5yipAVpNqTwhvvfA2GmTyoyrZ7DqcbKmPBXCEJyDbQKypBfZgnLRpJtoQ0XAbIuHweYnTvumRMk0rtEVfA5bOHatildFHjLllkDwQHbtiY-5Ryu76rAV7-ZKittA04Bx4KOWDMVZeKaJ61n9sTYQCXhK2fQ91yQrLgbNnUjgxinmi4NWp9PDFlRacxls497ISNEg0W9sn0Ja5LkBpyPijKcXP9ETfqs=w1280",
    "https://lh3.googleusercontent.com/sitesv/APaQ0SRC3iirO7gIGNOCPCELM80tFPUMLCm7akMWX6BDeX_NWISgsWWYjDBVjgpxzmCJkTgNtJunqeQ1LWS935bePLL_NcTmXq9R27ZVAf4knyL_5FAVb8_FXezpP8IW2mWGlS4dVdfNYJVVBtpo1wsTXY2t2ix3SbqBq03UGp3TrkQhPRfRZj1J9Ndca73ncJu2PVJgYe2GDZ5hTwDta60MU-Twzr4Pk20f_H4B=w1280",
    "https://lh3.googleusercontent.com/sitesv/APaQ0SRwIt-EI4R6cVFeLdK2S5ydpbcxq-j4STok-RXCX0o7-q_Ch8GBcZdbniE-SD0gBLSBQvqMzAELz5IfE7WU291S05pI1aw5qsfSmf9tf0g5hAx1RPXh-tmS7KjRrijkCqYkbV4lRYPuGEr1_Ol9cC4vWUj9eY-JuySg1wqYxoNdjsDeUb6HZNG6NQ5_xSWdzdZLMCbn3snFSlr1P__XDbCP6lEpcy9sGSYjXN4=w1280",
    "https://lh3.googleusercontent.com/sitesv/APaQ0SQF1_X6vd61u8leAxz9K1258y1KQREPr5S7SjnXpEUiNMFmJ5WT3Yx8inrd7Jav93PDba-KUvhRkcU18pgOM7v-E1ge9IUAsA3ejmaI8OicGvShy-YogjsHjEYY3wi2l9xWwNZtO8QTSBz7ZzHAG2PvAzX8Nr8Hj-NdIx2gJSr5kKnoSP7vKknNroqF5nfChx_Rpj71bu1ROrB35UeJ_7WwJJPYOqXnuqqTG3A=w1280",
    
    # Imagens da segunda galeria (4 imagens)
    "https://lh3.googleusercontent.com/sitesv/APaQ0SSNfD1lnxKooh3U7HSAnWPKJdDEmQ3mTnKGNnzSE8vS9xc0f6WDeJsV-aFSwL_FvN9_OlL2tOUQxRShB4RAwueFTbOuOk2xIZhBJkdhkLwg0HVreQ9QHdjBxkU1scKMPdDP16_GgX9GWUHCUL4Gmm_SNosMQ-891Q61HeODmewLIn76o3gmuI6v0gO3Pv7yT3ajomUXjUyk3Cyqcqrmc9pmnykcAxmbxiGE=w1280",
    "https://lh3.googleusercontent.com/sitesv/APaQ0SRpT9PJkrE6MfCoip-4YERwvZwhDi4yFIsVFDI46YpVvU3Eoi2y8KlMR2M0vO4hpbAJCUksjynprdoHyF8RqTG7BMMqyUKh0lyH2Qz5FCxsM7-UZ9bBwi4r5IIEFEaXAHBsIxmMhAYmZ4q5XxTEcAZ919eRw_LWd8H51HKrjJRJa1NsAP7xoNGLgWsSf90c-MIv9M1mcwVkbwPmT9X8hq4LIU_pkYQtZbPw=w1280",
    "https://lh3.googleusercontent.com/sitesv/APaQ0STEkBEjJppeHe49Hy1AnUOaUUDtnnm2b1Gzlw6397hUuM6ITVCrT5KK7qVeCyB9wYYFOTO8u5Evp_WXnkhKWdfd9D7S0mq7xqtr6h6fJxzRO6t59rZ4LgYdALTF14gw_st4tuj3GDkuZW1Nuz-eoHys2z78Ph_XYVRt4r_BRb-K2KtyvKwxWZv2qauh-QPKArVWtpE0iZN07j8yLy0pQdrb1Xeed7sOa_et=w1280",
    "https://lh3.googleusercontent.com/sitesv/APaQ0STk7toZv_gD26rAQ-dOu5OYo53bFNtev2kTWfhSp4nf_B1LgqNeBckH-V10OuDw49uYXB6S7FfHbc3eK5kwz9QbQJ8kxa-lTKvCUqsTcNn_zxIFyley76UpdLvlfRKijWwDPNXb4DDH3g-gwI54CjJiskNGpcRD53cqVwzM83o0V2x4g8Hlm_QdZPChklRzNiUDfvlWYY70I_taatAZ5WsTlRLr8ziZvrY6n58=w1280",
    
    # Imagem de fundo do footer
    "https://lh3.googleusercontent.com/sitesv/APaQ0SSTuGtjyNfq_0vkd7PBJ8g049akjLD4qPRUNzCyqigm3rpXatPDnzqpSbMRb_NsH8-vPxPR0rE2jLtG0mlUvOqPDlRvZVsdDVZWh50wjkIf6oKnpdZNl2XN8q1jPVJ8n5_328wdlc-SSfI9DDXN-KHbf1qzokXXFZWrxNEYizJAQNl0F3vW7xOxsmQ=w16383",
    
    # Ícones de redes sociais
    "https://lh3.googleusercontent.com/sitesv/APaQ0SQh1LGcTE7D83dBILyiAIO9WXwN5lXcEiXmEGjzp3Cd2XMhDoeRVHcu5XbighP6Y5_7xbjhzyUOz26OupwzhJ0Ac07sFTMEFkVmCYFsAI-CwdVCQKJlJKJguyNSbFkV_Wdt36j8XYWV_uL9Eq8kQdUr5oTw0tAD0L6BytLfDD3cg9rBwCqy3kEgKMPM3_5LugTv2ZxIif1o50Si",  # Instagram
    "https://lh3.googleusercontent.com/sitesv/APaQ0SS7EYPIL_gBksyk0FEzVgolOGvyUlvgAYwKrkPyMzPFBdyrHALYcnFo78mW4aXcBt1d0WfFUWeNZmPYdDxuVVD_k3Eb5zysv58EHb91SD55NTHCMCe4s20eJV8tf1pbUPXAoFwFyLhYEv2VTvcqgZ3zBIcW4z9GzSyw7F8XSWisd1jyAMPC9ebSMbG8rQOG2zr0he-A9UkDPwrK",  # WhatsApp
]

def criar_pasta_imagens():
    """Cria a pasta 'images' se não existir"""
    pasta = "images"
    if not os.path.exists(pasta):
        os.makedirs(pasta)
        print(f"✓ Pasta '{pasta}' criada")
    return pasta

def gerar_nome_arquivo(url, index):
    """Gera um nome de arquivo descritivo baseado na URL e índice"""
    # Mapear índices para nomes descritivos
    nomes = {
        0: "hero-background.jpg",
        1: "clinica-foto-1.jpg",
        2: "clinica-foto-2.jpg",
        3: "clinica-foto-3.jpg",
        4: "clinica-foto-4.jpg",
        5: "consultorio-1.jpg",
        6: "consultorio-2.jpg",
        7: "consultorio-3.jpg",
        8: "consultorio-4.jpg",
        9: "footer-background.jpg",
        10: "icon-instagram.png",
        11: "icon-whatsapp.png",
    }
    
    return nomes.get(index, f"imagem-{index + 1}.jpg")

def baixar_imagem(url, caminho_destino):
    """Baixa uma imagem da URL e salva no caminho especificado"""
    try:
        # Headers para simular um navegador
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        
        with open(caminho_destino, 'wb') as f:
            f.write(response.content)
        
        tamanho = len(response.content) / 1024  # Tamanho em KB
        return True, tamanho
    
    except Exception as e:
        return False, str(e)

def main():
    """Função principal"""
    print("=" * 60)
    print("EXTRATOR DE IMAGENS - Site Érica Evangelista")
    print("=" * 60)
    print()
    
    # Criar pasta de destino
    pasta_destino = criar_pasta_imagens()
    print()
    
    # Estatísticas
    total = len(imagens)
    sucesso = 0
    falhas = 0
    tamanho_total = 0
    
    print(f"Iniciando download de {total} imagens...\n")
    
    # Baixar cada imagem
    for index, url in enumerate(imagens):
        nome_arquivo = gerar_nome_arquivo(url, index)
        caminho_completo = os.path.join(pasta_destino, nome_arquivo)
        
        print(f"[{index + 1}/{total}] Baixando: {nome_arquivo}...", end=" ")
        
        resultado, info = baixar_imagem(url, caminho_completo)
        
        if resultado:
            tamanho_total += info
            sucesso += 1
            print(f"✓ OK ({info:.1f} KB)")
        else:
            falhas += 1
            print(f"✗ ERRO: {info}")
    
    # Resumo
    print()
    print("=" * 60)
    print("RESUMO DO DOWNLOAD")
    print("=" * 60)
    print(f"Total de imagens: {total}")
    print(f"Sucesso: {sucesso}")
    print(f"Falhas: {falhas}")
    print(f"Tamanho total: {tamanho_total / 1024:.2f} MB")
    print(f"Pasta de destino: {os.path.abspath(pasta_destino)}")
    print("=" * 60)
    print()
    
    # Criar arquivo de referência
    criar_arquivo_referencia(pasta_destino)

def criar_arquivo_referencia(pasta):
    """Cria um arquivo de referência com informações sobre as imagens"""
    referencia = """# REFERÊNCIA DE IMAGENS - Site Érica Evangelista

## Estrutura das Imagens Extraídas

### Imagens de Fundo
- `hero-background.jpg` - Imagem de fundo do header/hero section
- `footer-background.jpg` - Imagem de fundo do footer

### Fotos da Clínica (Primeira Galeria)
- `clinica-foto-1.jpg` - Foto 1 da clínica
- `clinica-foto-2.jpg` - Foto 2 da clínica
- `clinica-foto-3.jpg` - Foto 3 da clínica
- `clinica-foto-4.jpg` - Foto 4 da clínica

### Fotos do Consultório (Segunda Galeria)
- `consultorio-1.jpg` - Foto 1 do consultório
- `consultorio-2.jpg` - Foto 2 do consultório
- `consultorio-3.jpg` - Foto 3 do consultório
- `consultorio-4.jpg` - Foto 4 do consultório

### Ícones de Redes Sociais
- `icon-instagram.png` - Ícone do Instagram
- `icon-whatsapp.png` - Ícone do WhatsApp

## Como Usar no Novo Site

### 1. Copiar as imagens para o projeto
```bash
cp images/* c:/Users/tinoweb/Documents/clinicaConceito/images/
```

### 2. Atualizar os caminhos no HTML

**Hero Section (index.html):**
```html
<div class="relative bg-gradient-to-br from-primary-light/20">
    <img src="images/hero-background.jpg" alt="Background" class="absolute inset-0 w-full h-full object-cover opacity-30">
</div>
```

**Galeria de Fotos (local.html):**
```html
<div class="grid grid-cols-2 md:grid-cols-4 gap-4">
    <img src="images/clinica-foto-1.jpg" alt="Clínica AS Concept" class="w-full h-64 object-cover rounded-lg">
    <img src="images/clinica-foto-2.jpg" alt="Clínica AS Concept" class="w-full h-64 object-cover rounded-lg">
    <img src="images/clinica-foto-3.jpg" alt="Clínica AS Concept" class="w-full h-64 object-cover rounded-lg">
    <img src="images/clinica-foto-4.jpg" alt="Clínica AS Concept" class="w-full h-64 object-cover rounded-lg">
</div>
```

**Ícones de Redes Sociais (footer):**
```html
<a href="https://www.instagram.com/ericaevangelista.psi/" target="_blank">
    <img src="images/icon-instagram.png" alt="Instagram" class="w-8 h-8">
</a>
<a href="https://api.whatsapp.com/send?phone=5519991599367" target="_blank">
    <img src="images/icon-whatsapp.png" alt="WhatsApp" class="w-8 h-8">
</a>
```

## Otimização Recomendada

Para melhor performance, considere:
1. Comprimir as imagens usando TinyPNG ou similar
2. Criar versões responsivas (diferentes tamanhos)
3. Converter para formatos modernos (WebP)
4. Implementar lazy loading

## Notas
- Todas as imagens foram baixadas do site original
- Mantenha os créditos e direitos autorais apropriados
- As imagens estão em alta resolução (w1280 ou w16383)
"""
    
    caminho_ref = os.path.join(pasta, "REFERENCIA.md")
    with open(caminho_ref, 'w', encoding='utf-8') as f:
        f.write(referencia)
    
    print(f"✓ Arquivo de referência criado: {caminho_ref}\n")

if __name__ == "__main__":
    main()
