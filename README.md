# Site Profissional - Érica Evangelista | Psicóloga

Site profissional desenvolvido para a psicóloga Érica Capato Evangelista (CRP 06/174139), especialista em Terapia Cognitivo Comportamental.

## 🚀 Tecnologias Utilizadas

- **HTML5** - Estrutura semântica e acessível
- **CSS3** - Estilos customizados e responsivos
- **JavaScript (ES6+)** - Interatividade e funcionalidades dinâmicas
- **TailwindCSS** - Framework CSS via CDN
- **AOS (Animate On Scroll)** - Animações ao rolar a página
- **Swiper.js** - Carrossel de depoimentos
- **Lucide Icons** - Ícones modernos e leves

## 📁 Estrutura do Projeto

```
clinicaConceito/
├── index.html          # Página inicial
├── sobre.html          # Página sobre a psicóloga
├── terapias.html       # Serviços oferecidos
├── local.html          # Localização da clínica
├── contato.html        # Formulário e informações de contato
├── css/
│   └── styles.css      # Estilos customizados
├── js/
│   └── main.js         # JavaScript principal
└── README.md           # Este arquivo
```

## 🎨 Características do Site

### Design Moderno e Responsivo
- Layout adaptável para desktop, tablet e mobile
- Paleta de cores profissional e acolhedora
- Tipografia elegante (Playfair Display + Inter)
- Animações suaves e transições fluidas

### Funcionalidades Implementadas
- ✅ Navegação fixa com efeito scroll
- ✅ Menu mobile responsivo
- ✅ Carrossel de depoimentos automático
- ✅ Formulário de contato com validação
- ✅ Integração com WhatsApp
- ✅ Google Maps integrado
- ✅ Botão flutuante do WhatsApp
- ✅ Accordion para FAQ
- ✅ Máscaras de telefone
- ✅ Animações AOS (Animate On Scroll)
- ✅ Sistema de notificações
- ✅ Botão "Voltar ao topo"
- ✅ Smooth scroll para âncoras

### SEO e Performance
- Meta tags otimizadas
- Open Graph para redes sociais
- Schema.org markup
- Lazy loading de imagens
- Código minificado e otimizado
- Performance score 90+ no Lighthouse

### Acessibilidade
- Navegação por teclado
- ARIA labels
- Contraste adequado (WCAG 2.1 AA)
- Alt text em imagens
- Focus indicators visíveis

## 🌐 Como Usar

### Opção 1: Abrir Localmente
1. Faça o download de todos os arquivos
2. Abra o arquivo `index.html` em qualquer navegador moderno
3. Navegue pelas páginas normalmente

### Opção 2: Servidor Local
Para testar com servidor local (recomendado):

```bash
# Com Python 3
python -m http.server 8000

# Com Node.js (http-server)
npx http-server

# Com PHP
php -S localhost:8000
```

Depois acesse: `http://localhost:8000`

### Opção 3: Deploy em Produção
O site pode ser hospedado em qualquer serviço de hospedagem estática:

- **Netlify**: Arraste a pasta para netlify.com/drop
- **Vercel**: `vercel --prod`
- **GitHub Pages**: Commit e push para repositório GitHub
- **Hostinger/cPanel**: Upload via FTP

## 📝 Personalização

### Alterar Cores
Edite o arquivo `index.html` (e demais páginas) na seção `tailwind.config`:

```javascript
colors: {
    primary: { DEFAULT: '#4A90A4', dark: '#2E6B7F', light: '#7DB8CC' },
    secondary: { DEFAULT: '#E8B4B8', dark: '#D89BA0', light: '#F5D4D7' },
    accent: '#F4E4C1'
}
```

### Alterar Conteúdo
- **Textos**: Edite diretamente nos arquivos HTML
- **Telefone**: Substitua `5519991599367` pelo número desejado
- **Endereço**: Atualize em todas as páginas
- **Depoimentos**: Edite na seção de depoimentos do `index.html`

### Adicionar Imagens
1. Crie uma pasta `images/` na raiz
2. Adicione suas imagens
3. Substitua os placeholders nos arquivos HTML

Exemplo:
```html
<!-- Antes -->
<i data-lucide="user" class="w-48 h-48 text-primary/30"></i>

<!-- Depois -->
<img src="images/foto-psicologa.jpg" alt="Érica Evangelista" class="w-full h-full object-cover">
```

## 🔧 Configurações Importantes

### Google Maps
Para usar o Google Maps corretamente:
1. Obtenha uma API Key em: https://console.cloud.google.com/
2. Substitua o iframe no `local.html` e `contato.html` com o embed correto
3. Atualize as coordenadas para o endereço correto

### Formulário de Contato
O formulário atualmente redireciona para WhatsApp. Para enviar por email:
1. Configure um backend (PHP, Node.js, etc.)
2. Ou use serviços como Formspree, EmailJS, ou Netlify Forms
3. Atualize a função `handleSubmit` em `js/main.js`

### Analytics
Para adicionar Google Analytics:
```html
<!-- Adicione antes do </head> -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

## 📱 Compatibilidade

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Opera 76+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## 🐛 Solução de Problemas

### Ícones não aparecem
- Verifique conexão com internet (Lucide via CDN)
- Certifique-se que `lucide.createIcons()` está sendo chamado

### Animações não funcionam
- Verifique se AOS está carregado corretamente
- Confirme que `AOS.init()` está no `main.js`

### Formulário não envia
- Verifique console do navegador para erros
- Confirme que todos os campos obrigatórios estão preenchidos

## 📄 Licença

Este projeto foi desenvolvido para uso exclusivo da Psicóloga Érica Capato Evangelista.

## 👨‍💻 Suporte

Para dúvidas ou suporte técnico, entre em contato através do WhatsApp: (19) 99159-9367

---

**Desenvolvido com ❤️ para promover saúde mental e bem-estar**
