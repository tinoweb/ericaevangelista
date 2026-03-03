# 🖼️ Como Adicionar as Imagens ao Site

## ✅ O Que Já Foi Feito

O site já está **preparado para usar imagens**. Todas as páginas HTML foram atualizadas com tags `<img>` que apontam para a pasta `images/`.

### Estrutura Atual:
```
clinicaConceito/
├── images/               ← Pasta criada (vazia)
├── css/styles.css       ✅ Pronto
├── js/main.js           ✅ Pronto
├── index.html           ✅ Atualizado com imagens
├── sobre.html           ✅ Pronto
├── terapias.html        ✅ Pronto
├── local.html           ✅ Atualizado com galeria
├── contato.html         ✅ Pronto
└── GUIA_IMAGENS.md      ✅ Guia completo
```

## 📥 PASSO A PASSO: Baixar e Adicionar Imagens

### Passo 1: Baixar as Imagens do Site Original

**Opção A - Download Manual (Mais Fácil):**
1. Abra: https://www.ericaevangelista.com/local
2. Clique com **botão direito** em cada foto
3. Selecione **"Salvar imagem como..."**
4. Salve na pasta: `c:/Users/tinoweb/Documents/clinicaConceito/images/`

**Opção B - Via DevTools (Melhor Qualidade):**
1. Abra o site no Chrome
2. Pressione **F12** (DevTools)
3. Vá na aba **Network**
4. Recarregue a página (**Ctrl+R**)
5. Filtre por **Img**
6. Clique direito em cada imagem → **Open in new tab**
7. Salve em alta resolução

### Passo 2: Renomear as Imagens

Renomeie os arquivos baixados para os nomes esperados pelo site:

| Arquivo Baixado | Renomear Para |
|----------------|---------------|
| Foto da psicóloga | `psicologa-erica.jpg` |
| Foto 1 da clínica | `clinica-foto-1.jpg` |
| Foto 2 da clínica | `clinica-foto-2.jpg` |
| Foto 3 da clínica | `clinica-foto-3.jpg` |
| Foto 4 da clínica | `clinica-foto-4.jpg` |
| Foto 1 consultório | `consultorio-1.jpg` |
| Foto 2 consultório | `consultorio-2.jpg` |
| Foto 3 consultório | `consultorio-3.jpg` |
| Foto 4 consultório | `consultorio-4.jpg` |
| Ícone Instagram | `icon-instagram.png` |
| Ícone WhatsApp | `icon-whatsapp.png` |

### Passo 3: Colocar na Pasta Correta

Mova todos os arquivos para:
```
c:/Users/tinoweb/Documents/clinicaConceito/images/
```

### Passo 4: Testar o Site

1. Abra `index.html` no navegador
2. Verifique se as imagens aparecem
3. Teste todas as páginas

---

## 🎯 Imagens Usadas em Cada Página

### 📄 index.html (Página Inicial)
- ✅ `psicologa-erica.jpg` - Foto da psicóloga na seção "Sobre Mim"

### 📄 local.html (Localização)
- ✅ `clinica-foto-1.jpg` - Galeria da clínica (superior esquerdo)
- ✅ `clinica-foto-2.jpg` - Galeria da clínica (superior direito)
- ✅ `clinica-foto-3.jpg` - Galeria da clínica (inferior esquerdo)
- ✅ `clinica-foto-4.jpg` - Galeria da clínica (inferior direito)

### 📄 Todas as páginas (Footer)
- ⏳ `icon-instagram.png` - Ícone do Instagram (opcional)
- ⏳ `icon-whatsapp.png` - Ícone do WhatsApp (opcional)

---

## 🔄 Comportamento Atual

### ✅ Sistema de Fallback Inteligente

O site foi configurado com **fallback automático**:

- **Se a imagem EXISTE** → Mostra a imagem
- **Se a imagem NÃO EXISTE** → Mostra um fundo cinza neutro

Isso significa que o site **funciona perfeitamente** mesmo sem as imagens!

### Exemplo de Código Usado:
```html
<img src="images/clinica-foto-1.jpg" 
     alt="Clínica AS Concept" 
     class="w-full h-48 object-cover" 
     onerror="this.style.display='none'">
```

---

## 🎨 Alternativa: Usar Imagens Temporárias

Se não conseguir baixar as imagens originais agora, você pode:

### 1. Usar Fotos Genéricas (Temporário)

Baixe fotos gratuitas de:
- **Unsplash**: https://unsplash.com/s/photos/clinic
- **Pexels**: https://www.pexels.com/search/therapy-office/

Busque por:
- "medical clinic interior"
- "therapy room"
- "psychologist office"

### 2. Tirar Fotos Reais

A melhor opção é tirar fotos reais:
- ✅ Foto da psicóloga (profissional)
- ✅ Fotos do consultório
- ✅ Fotos da clínica
- ✅ Fotos do ambiente

---

## 📊 Checklist de Imagens

- [ ] `psicologa-erica.jpg` - Foto da psicóloga
- [ ] `clinica-foto-1.jpg` - Clínica (foto 1)
- [ ] `clinica-foto-2.jpg` - Clínica (foto 2)
- [ ] `clinica-foto-3.jpg` - Clínica (foto 3)
- [ ] `clinica-foto-4.jpg` - Clínica (foto 4)
- [ ] `consultorio-1.jpg` - Consultório (foto 1)
- [ ] `consultorio-2.jpg` - Consultório (foto 2)
- [ ] `consultorio-3.jpg` - Consultório (foto 3)
- [ ] `consultorio-4.jpg` - Consultório (foto 4)
- [ ] `icon-instagram.png` - Ícone Instagram (opcional)
- [ ] `icon-whatsapp.png` - Ícone WhatsApp (opcional)

---

## ⚡ Otimização (Após Adicionar)

Depois de adicionar as imagens, otimize-as:

### Ferramentas Online:
1. **TinyPNG**: https://tinypng.com/
2. **Squoosh**: https://squoosh.app/

### Tamanhos Recomendados:
- Fotos da galeria: **800x600px** (qualidade 80%)
- Foto da psicóloga: **600x800px** (qualidade 85%)
- Ícones: **64x64px** ou **128x128px**

---

## 🚀 Resultado Final

Quando você adicionar as imagens, o site ficará assim:

✅ **Página Inicial** - Foto profissional da psicóloga
✅ **Página Local** - Galeria 2x2 com fotos da clínica
✅ **Footer** - Ícones personalizados (opcional)

---

## 💡 Dica Importante

**O site já está 100% funcional!** As imagens são apenas um complemento visual. Você pode:

1. **Usar o site agora** (sem imagens)
2. **Adicionar imagens depois** (quando tiver tempo)
3. **Substituir gradualmente** (uma por vez)

O sistema de fallback garante que tudo funcione perfeitamente! 🎉

---

**Criado em**: 03/03/2026
**Última atualização**: 03/03/2026
