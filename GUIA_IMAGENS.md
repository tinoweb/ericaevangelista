# 📸 GUIA COMPLETO - Extração de Imagens do Site Original

## ⚠️ Problema Identificado

As imagens do Google Sites estão protegidas e **não podem ser baixadas via script automatizado** (erro 403 Forbidden).

## ✅ SOLUÇÃO: Download Manual das Imagens

### Método 1: Download Direto pelo Navegador (RECOMENDADO)

1. **Acesse a página**: https://www.ericaevangelista.com/local
2. **Clique com botão direito** em cada imagem
3. **Selecione** "Salvar imagem como..." ou "Save image as..."
4. **Salve** na pasta `c:/Users/tinoweb/Documents/clinicaConceito/images/`

### Método 2: Screenshot e Recorte

Se o método 1 não funcionar:
1. Tire screenshots da página
2. Use uma ferramenta de edição (Paint, Photoshop, GIMP)
3. Recorte as imagens individualmente
4. Salve na pasta `images/`

### Método 3: Inspecionar Elemento (Avançado)

1. Abra o site no Chrome/Edge
2. Pressione **F12** para abrir DevTools
3. Vá para a aba **Network**
4. Recarregue a página (**Ctrl+R**)
5. Filtre por **Img** (imagens)
6. Clique com botão direito em cada imagem → **Open in new tab**
7. Salve a imagem de alta resolução

---

## 📋 LISTA DE IMAGENS PARA BAIXAR

### 🎨 Imagem de Fundo do Header
- **Nome sugerido**: `hero-background.jpg`
- **Localização**: Fundo da seção superior (hero)
- **Descrição**: Imagem azul/verde com padrão

### 🏥 Galeria da Clínica (4 fotos)
- **Nome sugerido**: `clinica-foto-1.jpg` até `clinica-foto-4.jpg`
- **Localização**: Primeira galeria de 4 imagens
- **Descrição**: Fotos do espaço da Clínica AS Concept

### 🛋️ Galeria do Consultório (4 fotos)
- **Nome sugerido**: `consultorio-1.jpg` até `consultorio-4.jpg`
- **Localização**: Segunda galeria de 4 imagens
- **Descrição**: Fotos internas do consultório

### 🌅 Imagem de Fundo do Footer
- **Nome sugerido**: `footer-background.jpg`
- **Localização**: Fundo da seção do rodapé
- **Descrição**: Imagem de fundo escura

### 📱 Ícones de Redes Sociais
- **Nome sugerido**: `icon-instagram.png` e `icon-whatsapp.png`
- **Localização**: Rodapé do site
- **Descrição**: Ícones coloridos do Instagram e WhatsApp

---

## 🔄 ALTERNATIVA: Usar Imagens Genéricas

Se não conseguir baixar as imagens originais, você pode usar imagens genéricas gratuitas:

### Sites Recomendados (Imagens Gratuitas):
- **Unsplash**: https://unsplash.com/s/photos/clinic
- **Pexels**: https://www.pexels.com/search/medical-office/
- **Pixabay**: https://pixabay.com/images/search/therapy-room/

### Buscar por:
- "medical clinic interior"
- "therapy room"
- "psychologist office"
- "modern clinic"
- "consultation room"

---

## 📂 ESTRUTURA DE PASTAS

```
clinicaConceito/
├── images/
│   ├── hero-background.jpg
│   ├── clinica-foto-1.jpg
│   ├── clinica-foto-2.jpg
│   ├── clinica-foto-3.jpg
│   ├── clinica-foto-4.jpg
│   ├── consultorio-1.jpg
│   ├── consultorio-2.jpg
│   ├── consultorio-3.jpg
│   ├── consultorio-4.jpg
│   ├── footer-background.jpg
│   ├── icon-instagram.png
│   └── icon-whatsapp.png
├── css/
│   └── styles.css
├── js/
│   └── main.js
├── index.html
├── sobre.html
├── terapias.html
├── local.html
└── contato.html
```

---

## 🎯 COMO USAR AS IMAGENS NO SITE

### 1. Hero Section (Página Inicial)

**Arquivo**: `index.html`

```html
<!-- Substituir o ícone por imagem real -->
<div class="relative">
    <div class="absolute -inset-4 bg-gradient-to-r from-primary/20 to-secondary/20 rounded-3xl transform rotate-3"></div>
    <div class="relative rounded-3xl overflow-hidden h-96">
        <img src="images/hero-background.jpg" alt="Clínica AS Concept" class="w-full h-full object-cover">
    </div>
</div>
```

### 2. Galeria de Fotos (Página Local)

**Arquivo**: `local.html`

```html
<!-- Substituir os placeholders por imagens reais -->
<div class="grid md:grid-cols-2 gap-8 mb-16">
    <div class="rounded-2xl overflow-hidden shadow-lg">
        <img src="images/clinica-foto-1.jpg" alt="Clínica AS Concept - Recepção" class="w-full h-64 object-cover">
    </div>
    <div class="rounded-2xl overflow-hidden shadow-lg">
        <img src="images/clinica-foto-2.jpg" alt="Clínica AS Concept - Sala de Espera" class="w-full h-64 object-cover">
    </div>
    <div class="rounded-2xl overflow-hidden shadow-lg">
        <img src="images/clinica-foto-3.jpg" alt="Clínica AS Concept - Corredor" class="w-full h-64 object-cover">
    </div>
    <div class="rounded-2xl overflow-hidden shadow-lg">
        <img src="images/clinica-foto-4.jpg" alt="Clínica AS Concept - Fachada" class="w-full h-64 object-cover">
    </div>
</div>
```

### 3. Galeria do Consultório

```html
<div class="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
    <img src="images/consultorio-1.jpg" alt="Consultório" class="w-full h-48 object-cover rounded-lg">
    <img src="images/consultorio-2.jpg" alt="Consultório" class="w-full h-48 object-cover rounded-lg">
    <img src="images/consultorio-3.jpg" alt="Consultório" class="w-full h-48 object-cover rounded-lg">
    <img src="images/consultorio-4.jpg" alt="Consultório" class="w-full h-48 object-cover rounded-lg">
</div>
```

### 4. Ícones de Redes Sociais (Footer)

**Todos os arquivos HTML**

```html
<!-- Substituir os ícones Lucide por imagens -->
<div class="flex items-center space-x-4">
    <a href="https://www.instagram.com/ericaevangelista.psi/" target="_blank" class="hover:opacity-80 transition-opacity">
        <img src="images/icon-instagram.png" alt="Instagram" class="w-8 h-8">
    </a>
    <a href="https://api.whatsapp.com/send?phone=5519991599367&text=Olá" target="_blank" class="hover:opacity-80 transition-opacity">
        <img src="images/icon-whatsapp.png" alt="WhatsApp" class="w-8 h-8">
    </a>
</div>
```

---

## 🎨 OTIMIZAÇÃO DE IMAGENS

Após baixar as imagens, otimize-as para melhor performance:

### Ferramentas Online Gratuitas:
1. **TinyPNG**: https://tinypng.com/ (compressão sem perda de qualidade)
2. **Squoosh**: https://squoosh.app/ (Google, várias opções)
3. **Compressor.io**: https://compressor.io/

### Tamanhos Recomendados:
- **Hero Background**: 1920x1080px (Full HD)
- **Fotos da Galeria**: 800x600px
- **Ícones**: 64x64px ou 128x128px

### Formatos Recomendados:
- **Fotos**: JPG (qualidade 80-85%)
- **Ícones**: PNG (com transparência)
- **Moderno**: WebP (melhor compressão)

---

## 📝 CHECKLIST DE IMPLEMENTAÇÃO

- [ ] Criar pasta `images/` no projeto
- [ ] Baixar imagem de fundo do header
- [ ] Baixar 4 fotos da clínica
- [ ] Baixar 4 fotos do consultório
- [ ] Baixar imagem de fundo do footer
- [ ] Baixar ícone do Instagram
- [ ] Baixar ícone do WhatsApp
- [ ] Otimizar todas as imagens
- [ ] Atualizar `index.html` com imagens
- [ ] Atualizar `sobre.html` com imagens
- [ ] Atualizar `local.html` com imagens
- [ ] Atualizar `contato.html` com imagens
- [ ] Testar todas as páginas
- [ ] Verificar responsividade
- [ ] Verificar performance (Lighthouse)

---

## 🆘 PRECISA DE AJUDA?

Se tiver dificuldades para baixar as imagens:

1. **Tire screenshots** da página completa
2. **Envie para mim** que posso ajudar a recortar
3. Ou use **imagens genéricas** temporariamente
4. Depois substitua pelas fotos reais da clínica

---

## 💡 DICA PROFISSIONAL

Para um site profissional, considere:
- Contratar um **fotógrafo profissional** para fotos da clínica
- Criar imagens **consistentes** com a identidade visual
- Usar **fotos reais** da psicóloga e do espaço
- Evitar **stock photos** genéricas

---

**Criado em**: 03/03/2026
**Projeto**: Site Profissional - Érica Evangelista Psicóloga
