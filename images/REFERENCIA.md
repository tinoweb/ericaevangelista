# REFERÊNCIA DE IMAGENS - Site Érica Evangelista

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
