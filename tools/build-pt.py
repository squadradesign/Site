#!/usr/bin/env python3
"""Builds the Portuguese pages in pt/ from the English pages.

Run from the repository root after changing any English page:
    python3 tools/build-pt.py
Then review the PT texts below (T and RAW) for any new English sentence.
"""
import re, os, sys

PAGES = ['index.html', 'work.html', 'studio.html', 'services.html', 'contact.html']
DOMAIN = 'https://squadradsgn.com.br'

# Exact text nodes and attribute values: English -> Portuguese
T = {
 # meta / titles
 'Squadra — Design Studio': 'Squadra — Estúdio de Design',
 'Squadra is a design studio for brand identity, packaging and graphic design. Strategic, human and direct.':
  'A Squadra é um estúdio de design de identidade visual, embalagens e design gráfico. Estratégico, humano e direto.',
 'Selected brand identity, packaging and graphic design projects.': 'Projetos selecionados de identidade visual, embalagens e design gráfico.',
 'Work — Squadra': 'Projetos — Squadra',
 'A small design studio: the person you talk to is the person who makes the work.': 'Um estúdio de design pequeno: quem conversa com você é quem cria o projeto.',
 'Studio — Squadra': 'Estúdio — Squadra',
 'Brand identity, packaging and graphic design with a closed scope.': 'Identidade visual, embalagens e design gráfico com escopo fechado.',
 'Services — Squadra': 'Serviços — Squadra',
 'Tell us about your project. We reply in one working day.': 'Conte sobre o seu projeto. Respondemos em um dia útil.',
 'Contact — Squadra': 'Contato — Squadra',
 'Portrait of the designer behind Squadra': 'Retrato da designer por trás da Squadra',
 'The designer behind Squadra sketching on a tablet': 'A designer por trás da Squadra desenhando em um tablet',
 'The designer behind Squadra working at the computer': 'A designer por trás da Squadra trabalhando no computador',
 'Poster for a psychology practice, framed on a dark blue wall': 'Pôster de um consultório de psicologia, emoldurado em uma parede azul-escura',
 'Caseirinhos bread packaging on a breakfast table': 'Embalagens de pão Caseirinhos em uma mesa de café da manhã',
 'Pinea Construtora sign in front of a building under construction': 'Placa da Pinea Construtora em frente a um prédio em construção',
 'Construction | Brand Identity': 'Construção | Identidade visual',
 'Kidswear | Brand Identity': 'Vestuário infantil | Identidade visual',
 'Bakery | Packaging Design': 'Padaria | Design de embalagens',
 'Gifts &amp; Events | Packaging Design': 'Presentes e eventos | Design de embalagens',
 'Psychology | Brand Identity': 'Psicologia | Identidade visual',
 'Image coming soon': 'Imagem em breve',
 'Presentation': 'Apresentações',
 'View project': 'Ver projeto',
 'Cozy office with plants, armchairs and a deep green poster that reads A mudança acontece no espaço entre a escuta e o acolher': 'Consultório aconchegante com plantas, poltronas e um pôster verde profundo com a frase A mudança acontece no espaço entre a escuta e o acolher',
 'André, psychologist': 'André, psicólogo',
 "Child smiling as he receives a Mini Mates shopping bag with the bear mascot in a kids' clothing store": 'Criança sorrindo ao receber uma sacola da Mini Mates com o mascote urso em uma loja de roupa infantil',
 'Pinea Construtora site sign on a concrete building under construction': 'Placa de obra da Pinea Construtora em um prédio de concreto em construção',
 'One wine, one story': 'Um vinho, uma história',
 'Three wine bottles with custom labels for FAB Áudio e Vídeo, a wedding monogram and Pinea Construtora on a wooden table': 'Três garrafas de vinho com rótulos personalizados da FAB Áudio e Vídeo, de um casamento e da Pinea Construtora sobre uma mesa de madeira',
 'Graphic Design Project': 'Projeto de Design Gráfico',
 # nav / footer
 'Work': 'Projetos', 'Studio': 'Estúdio', 'Services': 'Serviços', 'Contact': 'Contato',
 'Start a project': 'Começar um projeto',
 'Navigation': 'Navegação', 'Connect with us': 'Fale com a gente',
 'Squadra is a design studio for brands that want to communicate with clarity.':
  'A Squadra é um estúdio de design para marcas que querem se comunicar com clareza.',
 'Brand identity, packaging and graphic design.': 'Identidade visual, embalagens e design gráfico.',
 '© 2026 Squadra. All rights reserved.': '© 2026 Squadra. Todos os direitos reservados.',
 # disciplines
 'Brand Identity': 'Identidade Visual', 'Packaging Design': 'Design de Embalagens', 'Graphic Design': 'Design Gráfico',
 'Strategic Presentations': 'Apresentações Estratégicas', 'Editorial Design': 'Design Editorial',
 'Presentations': 'Apresentações', 'Presentations & Editorial': 'Apresentações e Editorial',
 # home
 'Now booking new projects': 'Agenda aberta para novos projetos',
 'See our work': 'Ver projetos',
 'Identity': 'Identidade', 'Packaging': 'Embalagens', 'Editorial': 'Editorial',
 'And every detail considered': 'E cada detalhe pensado',
 'Designed for clarity, character, and craft': 'Pensado para clareza, personalidade e cuidado',
 'Squadra turns complex ideas into clear visual communication. We bring the technical rigor of packaging and print production, and a teacher’s way of organizing content, to every brand, deck and label.':
  'A Squadra transforma ideias complexas em comunicação visual clara. Leva o rigor técnico da produção de embalagens e impressos, e o jeito de uma professora de organizar conteúdo, para cada marca, apresentação e rótulo.',
 'About the studio': 'Sobre o estúdio',
 'Selected Work': 'Projetos selecionados',
 'A selection of ideas made real.': 'Uma seleção de ideias que viraram realidade.',
 'Each project begins with a question and ends with a brand experience built to connect.':
  'Cada projeto começa com uma pergunta e termina com uma experiência de marca feita para criar conexão.',
 'View all projects': 'Ver todos os projetos',
 'What we do': 'O que fazemos',
 'Logos, color, typography and the system that keeps a brand consistent.': 'Logo, cores, tipografia e o sistema que mantém a marca consistente.',
 "Packaging that stands out on the shelf and tells the product's story.": 'Embalagens que se destacam na prateleira e contam a história do produto.',
 'Presentations, editorial pieces and materials that communicate with clarity.': 'Apresentações, peças editoriais e materiais que comunicam com clareza.',
 'Our approach': 'Como trabalhamos',
 'A clear and direct process.': 'Um processo claro e direto.',
 'Closed scope, documented steps and quick check-ins along the way. You always know where the project stands and what comes next.':
  'Escopo fechado, etapas documentadas e alinhamentos rápidos ao longo do caminho. Você sempre sabe em que ponto o projeto está e qual é o próximo passo.',
 '01 Brief': '01 Briefing', '02 Direction': '02 Direção', '03 Design': '03 Criação', '04 Delivery': '04 Entrega',
 'We align on goals, audience and scope before any design starts.': 'Alinhamos objetivos, público e escopo antes de começar a criar.',
 'We define the strategic and visual direction together.': 'Definimos juntos a direção estratégica e visual.',
 'We build step by step, with updates you can follow anytime.': 'Construímos passo a passo, com atualizações que você acompanha quando quiser.',
 'Organized, print-ready files and guidance to use them.': 'Arquivos organizados, prontos para impressão, e orientação para usá-los.',
 'Studio snapshot': 'O estúdio em resumo',
 'Small by design. Direct by nature.': 'Pequeno por escolha. Direto por natureza.',
 'Squadra is a small design studio, so you work directly with the person designing your project. Clear scope, clear communication, no surprises.':
  'A Squadra é um estúdio de design pequeno: você fala direto com quem cria o seu projeto. Escopo claro, comunicação clara, sem surpresas.',
 'Meet the studio': 'Conhecer o estúdio',
 'Direct contact, no middlemen': 'Contato direto, sem intermediários',
 'Closed scope, no surprises': 'Escopo fechado, sem surpresas',
 'Print-ready, technically precise files': 'Arquivos prontos para impressão, tecnicamente precisos',
 'Strategy from brief to delivery': 'Estratégia do briefing à entrega',
 "Have a good idea in progress? Let's give it a clear direction.": 'Tem uma boa ideia em andamento? Vamos dar a ela uma direção clara.',
 "Tell us about your project and where you want it to go. We'll reply with a clear next step.":
  'Conte sobre o seu projeto e aonde você quer chegar. Respondemos com um próximo passo claro.',
 'Tell us about your project': 'Conte sobre o seu projeto',
 'Message us': 'Mandar mensagem',
 # work
 'Our work': 'Projetos',
 'Selected work, shaped by strategy and craft.': 'Projetos selecionados, guiados por estratégia e cuidado.',
 'Identity, packaging and graphic design projects, each built around a clear message.':
  'Projetos de identidade visual, embalagens e design gráfico, cada um construído em torno de uma mensagem clara.',
 'Closed scope': 'Escopo fechado', 'All': 'Todos',
 'New projects in this category are coming soon.': 'Novos projetos nesta categoria em breve.',
 "Have a project in mind? Let's give it a clear direction.": 'Tem um projeto em mente? Vamos dar a ele uma direção clara.',
 "Tell us what you're building. We'll reply in one working day.": 'Conte o que você está construindo. Respondemos em um dia útil.',
 # studio
 'The studio': 'O estúdio',
 'Clear design starts with clear communication.': 'Design claro começa com comunicação clara.',
 'Squadra is a design studio for brands that want to communicate with clarity. Brand identity, packaging and graphic design, built step by step with a closed scope.':
  'A Squadra é um estúdio de design para marcas que querem se comunicar com clareza. Identidade visual, embalagens e design gráfico, construídos passo a passo e com escopo fechado.',
 "Let's talk": 'Vamos conversar',
 'Our belief': 'No que acreditamos',
 'Clarity': 'Clareza', 'Organization': 'Organização', 'Craft': 'Cuidado', 'Consistency': 'Consistência',
 'We believe good design should be both strategic and easy to use.': 'Acreditamos que um bom design precisa ser estratégico e fácil de usar.',
 'It should show what makes your business different, connect with the right people and work in the real world: on shelves, screens and paper.':
  'Ele deve mostrar o que torna o seu negócio diferente, conectar com as pessoas certas e funcionar no mundo real: na prateleira, na tela e no papel.',
 'See the work': 'Ver projetos',
 'What makes Squadra': 'O que faz a Squadra',
 'Strategy before layout': 'Estratégia antes do layout',
 'We define the central idea before we design the layout.': 'Definimos a ideia central antes de desenhar o layout.',
 'Open dialogue': 'Diálogo aberto',
 "You always know what's happening and what comes next.": 'Você sempre sabe o que está acontecendo e o que vem a seguir.',
 'Craft in the details': 'Cuidado nos detalhes',
 'Every layout, color and file has a reason.': 'Cada layout, cor e arquivo tem um motivo.',
 'Built to last': 'Feito para durar',
 'Consistent systems that grow with your brand.': 'Sistemas consistentes que crescem com a sua marca.',
 'How we work': 'Como trabalhamos',
 'We keep it clear and direct.': 'Mantemos tudo claro e direto.',
 'You’ll always know what we’re solving, why a direction makes sense and what comes next.':
  'Você sempre vai saber o que estamos resolvendo, por que uma direção faz sentido e o que vem a seguir.',
 'Brief': 'Briefing', 'Direction': 'Direção', 'Design': 'Criação', 'Delivery': 'Entrega',
 "We listen, discuss and define what the project needs and what's in scope.": 'Ouvimos, conversamos e definimos o que o projeto precisa e o que entra no escopo.',
 'We turn the brief into a clear creative direction.': 'Transformamos o briefing em uma direção criativa clara.',
 'Organized, print-ready files and everything you need to use them.': 'Arquivos organizados, prontos para impressão, e tudo o que você precisa para usá-los.',
 'The designer': 'A designer',
 'The person behind Squadra.': 'Quem está por trás da Squadra.',
 'A small studio, so the person you talk to at the start is the person who makes the work.':
  'Um estúdio pequeno: quem conversa com você no início é quem cria o projeto.',
 'Work with us': 'Trabalhe com a gente',
 'Ready to give your project direction?': 'Pronto para dar direção ao seu projeto?',
 # services
 'Design with a clear scope and a clear message.': 'Design com escopo claro e mensagem clara.',
 'Brand identity, packaging and graphic design for brands that want to communicate better. Every project starts with a closed scope, so you always know what’s included.':
  'Identidade visual, embalagens e design gráfico para marcas que querem se comunicar melhor. Todo projeto começa com escopo fechado, para você saber exatamente o que está incluído.',
 'Ways to work': 'Formas de trabalhar',
 'Three ways to work together.': 'Três formas de trabalhar juntos.',
 'Single project': 'Projeto único',
 'For a specific need, like a logo, a label or a deck.': 'Para uma necessidade específica, como um logo, um rótulo ou uma apresentação.',
 'Deliverables may include': 'Entregas podem incluir',
 'Packaging and labels · Presentations · Websites · Custom projects': 'Embalagens e rótulos · Apresentações · Sites · Personalizados',
 'Brand package': 'Pacote de marca',
 'For brands that need a complete, consistent identity.': 'Para marcas que precisam de uma identidade completa e consistente.',
 'Identity system · Guidelines · Key applications': 'Sistema de identidade · Manual da marca · Principais aplicações',
 'Ongoing support': 'Acompanhamento contínuo',
 'For brands that need design regularly, with the same standard.': 'Para marcas que precisam de design com frequência, sempre no mesmo padrão.',
 'Recurring pieces · Presentations · Social and print': 'Peças recorrentes · Apresentações · Redes sociais e impressos',
 'Logo, color, typography and guidelines that keep your brand consistent.': 'Logo, cores, tipografia e manual que mantêm a sua marca consistente.',
 'Labels and packaging with strategic layout and print-ready files.': 'Rótulos e embalagens com layout estratégico e arquivos prontos para impressão.',
 'Digital and printed materials, from social posts to catalogs.': 'Materiais digitais e impressos, de posts para redes sociais a catálogos.',
 'Decks, ebooks and reports with clear structure and a didactic flow.': 'Apresentações, e-books e relatórios com estrutura clara e leitura didática.',
 'Scope': 'Escopo',
 'Every project has a closed scope, agreed before we start.': 'Todo projeto tem escopo fechado, combinado antes de começar.',
 'Tell us what you need and we’ll reply with a clear proposal and next step.': 'Conte o que você precisa e respondemos com uma proposta clara e o próximo passo.',
 # contact
 "Let's talk about your project.": 'Vamos conversar sobre o seu projeto.',
 'Tell us what you’re building and what you need. We’ll reply with a clear next step.':
  'Conte o que você está construindo e do que precisa. Respondemos com um próximo passo claro.',
 'Reply in one working day': 'Resposta em um dia útil',
 'Contact details': 'Contato',
 'Email': 'E-mail', 'Location': 'Local', 'Brazil': 'Brasil',
 'Not sure where to start? Send a quick message on WhatsApp.': 'Não sabe por onde começar? Mande uma mensagem rápida pelo WhatsApp.',
 'Name *': 'Nome *', 'Email *': 'E-mail *',
 'Brand or business': 'Marca ou empresa',
 'What do you need help with? *': 'Com o que você precisa de ajuda? *',
 'Select an option': 'Selecione uma opção',
 'Something else': 'Outra coisa',
 'Estimated budget (optional)': 'Orçamento estimado (opcional)',
 'Ideal timeline (optional)': 'Prazo ideal (opcional)',
 'Tell us a little about your project *': 'Conte um pouco sobre o seu projeto *',
 'Send message': 'Enviar mensagem',
 "Thank you! We'll reply soon.": 'Obrigada! Responderemos em breve.',
 'New project inquiry, squadra website': 'Novo contato pelo site da squadra (PT)',
 'Want to see the work first?': 'Quer ver os projetos primeiro?',
 'Browse a selection of identity, packaging and graphic design projects.': 'Veja uma seleção de projetos de identidade visual, embalagens e design gráfico.',
}

# Sentences split across several tags, replaced as raw HTML
RAW = {
 '<h1>We shape clear <span class="hl">brands</span> and stronger <span class="hl" style="transform:rotate(2deg)">stories</span></h1>':
 '<h1>Criamos <span class="hl" style="transform:rotate(2deg)">marcas</span> claras e <span class="hl" style="transform:rotate(-2deg);margin-top:.22em">histórias</span> mais fortes</h1>',
 'Brand, packaging and<br>graphic design studio': 'Estúdio de identidade visual,<br>embalagens e design gráfico',
 'Good design starts with<br>a clear message.': 'Um bom design começa com<br>uma mensagem clara.',
 'Good design<br>starts with a<br>clear message.': 'Um bom design<br>começa com uma<br>mensagem clara.',
 'IDENTITY&#160;&#160;•&#160;&#160;PACKAGING&#160;&#160;•&#160;&#160;GRAPHIC&#160;&#160;•&#160;&#160;': 'IDENTIDADE&#160;&#160;•&#160;&#160;EMBALAGENS&#160;&#160;•&#160;&#160;GRÁFICO&#160;&#160;•&#160;&#160;',
 'Three disciplines,<br>one clear voice.': 'Três frentes,<br>uma voz clara.',
 'Strategic and practical,<br>in equal measure': 'Estratégico e prático,<br>na mesma medida',
 'Four principles that<br>shape every project.': 'Quatro princípios que<br>guiam cada projeto.',
 'We make brands<br>easier to recognize,<br>understand, and choose.': 'Fazemos marcas mais fáceis<br>de reconhecer,<br>entender e escolher.',
}

def to_pt(s, page):
    for en, pt in RAW.items():
        s = s.replace(en, pt)
    def node(m):
        a, t, b = m.group(1), m.group(2), m.group(3)
        return '>' + a + T.get(t, t) + b + '<' if t in T else m.group(0)
    s = re.sub(r'>(\s*)([^<>]*?[A-Za-z][^<>]*?)(\s*)<', node, s)
    s = re.sub(r'((?:content|alt|aria-label|value)=")([^"]+)(")', lambda m: m.group(1) + T.get(m.group(2), m.group(2)) + m.group(3), s)
    s = s.replace('<html lang="en">', '<html lang="pt-BR">')
    # assets live one folder up
    s = re.sub(r'(href|src|srcset)="(styles\.css|script\.js|assets/)', r'\1="../\2', s)
    # language switch: PT active, EN points to the English page
    s = s.replace('<a href="%s" class="on" aria-current="true">EN</a><span>/</span><a href="pt/%s" hreflang="pt-BR">PT</a>' % (page, page),
                  '<a href="../%s" hreflang="en">EN</a><span>/</span><a href="%s" class="on" aria-current="true">PT</a>' % (page, page))
    return s

def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(os.path.join(root, 'pt'), exist_ok=True)
    left = set()
    for p in PAGES:
        s = to_pt(open(os.path.join(root, p), encoding='utf-8').read(), p)
        open(os.path.join(root, 'pt', p), 'w', encoding='utf-8').write(s)
        body = re.sub(r'<svg.*?</svg>|<script.*?</script>|<!--.*?-->|<head>.*?</head>', '', s, flags=re.S)
        for t in re.findall(r'>\s*([^<>]*[A-Za-z]{3,}[^<>]*?)\s*<', body):
            if t in T and T[t] != t: left.add(t)
    print('pt/ updated:', ', '.join(PAGES))
    if left: print('Not translated:', left)
    import runpy
    runpy.run_path(os.path.join(root, 'tools', 'build-projects.py'), run_name='__main__')

if __name__ == '__main__':
    main()
