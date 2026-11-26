"""Conteúdo padrão do site. Tudo aqui é editável pelo painel /admin.

Informações que dependem de fontes oficiais ou da própria Escola Paulo Freire
estão marcadas entre colchetes para revisão. Não publique esses trechos sem
confirmar com a fonte indicada.
"""

# (chave, grupo, tipo, rótulo, valor padrão)
# tipos: text (linha), long (texto longo), url (link), image (URL de imagem)
FIELDS = [
    ("site.name", "Geral", "text", "Nome do site",
     "Paraisópolis: uma comunidade, milhares de histórias"),
    ("site.description", "Geral", "long", "Descrição para buscadores (SEO, ~160 caracteres)",
     "Conheça a história, a cultura, as pessoas e a Escola Paulo Freire em Paraisópolis, na zona sul de São Paulo."),
    ("site.contact_email", "Geral", "text", "E-mail de contato", ""),
    ("site.footer_note", "Geral", "long", "Texto do rodapé",
     "Conteúdo produzido com a comunidade. Informações sujeitas a revisão e atualização."),
    ("link.instagram", "Links", "url", "Instagram (URL)", ""),
    ("link.escola", "Links", "url", "Site ou página da Escola Paulo Freire (URL)", ""),

    ("home.title", "Início", "text", "Título principal",
     "PARAISÓPOLIS: UMA COMUNIDADE, MILHARES DE HISTÓRIAS."),
    ("home.subtitle", "Início", "long", "Subtítulo",
     "Conheça a história, a cultura, as pessoas e a força de uma comunidade que faz parte de São Paulo."),
    ("home.hero_image", "Início", "image", "Foto panorâmica do topo (URL)", ""),

    ("about.location", "Conheça Paraisópolis", "long", "Localização em São Paulo",
     "Paraisópolis fica na zona sul de São Paulo, na região do Morumbi, próxima a bairros de alto padrão. "
     "[Revisar com fonte: Prefeitura de São Paulo ou IBGE.]"),
    ("about.history", "Conheça Paraisópolis", "long", "História",
     "A comunidade se formou a partir de um processo de ocupação urbana comum a várias favelas paulistanas. "
     "[Inserir marcos históricos verificados, com fonte.]"),
    ("about.growth", "Conheça Paraisópolis", "long", "Formação e crescimento",
     "Ao longo das décadas, a comunidade ganhou novas casas, ruas e serviços. "
     "[Inserir dados de crescimento populacional com fonte: IBGE.]"),
    ("about.culture", "Conheça Paraisópolis", "long", "Cultura local",
     "Festas, religiosidade, música, esporte e encontros de rua fazem parte da vida local. "
     "[Descrever manifestações culturais com relatos autorizados.]"),
    ("about.commerce", "Conheça Paraisópolis", "long", "Comércio",
     "Pequenos negócios, feiras e serviços de bairro sustentam grande parte da economia do cotidiano. "
     "[Inserir exemplos reais e autorizados.]"),
    ("about.daily", "Conheça Paraisópolis", "long", "Cotidiano dos moradores",
     "Trabalho, escola, transporte e a vida de vizinhança compõem o dia a dia. "
     "[Inserir relatos autorizados dos moradores.]"),
    ("about.social", "Conheça Paraisópolis", "long", "Projetos sociais",
     "Iniciativas comunitárias, coletivos e projetos educacionais atuam na região. "
     "[Listar projetos com nome e fonte.]"),
    ("about.importance", "Conheça Paraisópolis", "long", "Importância para a cidade",
     "Paraisópolis é parte essencial de São Paulo: abriga uma grande população, uma economia viva e uma cultura própria. "
     "[Revisar com dados oficiais.]"),
    ("about.image", "Conheça Paraisópolis", "image", "Foto da seção (URL)", ""),

    ("culture.intro", "Cultura e comunidade", "long", "Texto de introdução",
     "A galeria reúne ruas, comércio, arte urbana, eventos e o cotidiano de quem vive na comunidade."),

    ("school.intro", "Escola Paulo Freire", "long", "Apresentação da escola",
     "[Preencher no painel: apresentação oficial da Escola Paulo Freire, incluindo história, endereço, "
     "etapas de ensino e projeto pedagógico.]"),
    ("school.importance", "Escola Paulo Freire", "long", "Importância da educação",
     "Para crianças e jovens da comunidade, a educação amplia horizontes, abre caminhos profissionais "
     "e fortalece a autonomia."),
    ("school.learning", "Escola Paulo Freire", "long", "Aprendizado e desenvolvimento",
     "O aprendizado vai além dos conteúdos: envolve convivência, criatividade, pensamento crítico e participação. "
     "[Complementar com relatos autorizados.]"),
    ("school.teachers", "Escola Paulo Freire", "long", "Papel dos professores",
     "Os educadores são referência de cuidado, orientação e possibilidades. "
     "[Complementar com informações verificadas pela escola.]"),
    ("school.transformation", "Escola Paulo Freire", "long", "Educação como transformação social",
     "Educar é também transformar a realidade: a escola conecta a comunidade ao conhecimento e às oportunidades da cidade. "
     "Paulo Freire defendia uma educação dialógica, em que quem aprende também participa de ensinar."),
    ("school.image", "Escola Paulo Freire", "image", "Foto da escola (URL, somente se autorizada)", ""),

    ("gallery.intro", "Galeria", "long", "Texto de introdução",
     "Fotografias da comunidade, da educação e da escola, quando autorizadas."),
    ("curiosities.intro", "Curiosidades", "long", "Texto de introdução",
     "Curiosidades com fontes indicadas. Revise cada item antes de publicar."),
    ("sources.list", "Fontes", "long", "Fontes consultadas (uma por linha)",
     "Prefeitura de São Paulo: portal oficial\n"
     "IBGE: Censos e estatísticas\n"
     "Escola Paulo Freire: informações oficiais (a confirmar)"),
]

GALLERY_CATEGORIES = [
    "Ruas e paisagens",
    "Comércio",
    "Cultura",
    "Arte urbana",
    "Eventos comunitários",
    "Projetos sociais",
    "Cotidiano",
    "Educação",
]

CURIOSITY_CATEGORIES = [
    "Paraisópolis",
    "Cultura local",
    "História",
    "Educação",
    "Iniciativas comunitárias",
]

# (título, texto, fonte, categoria): exemplos a confirmar antes de publicar
DEFAULT_CURIOSITIES = [
    ("Uma das maiores comunidades da cidade",
     "Paraisópolis está entre as maiores comunidades de São Paulo, com grande população vivendo em um mesmo território.",
     "A confirmar: IBGE (Censo)", "Paraisópolis"),
    ("Vizinha de bairros de alto padrão",
     "A comunidade fica próxima ao Morumbi, o que torna visível a desigualdade urbana da cidade.",
     "A confirmar: mapas oficiais", "Paraisópolis"),
    ("Iniciativas que nascem da própria comunidade",
     "Projetos culturais, esportivos e educacionais são parte importante da vida local.",
     "A confirmar: relatos e reportagens", "Iniciativas comunitárias"),
]
