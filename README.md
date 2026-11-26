# Paraisópolis · Site e Escola Paulo Freire

Site institucional e cultural sobre Paraisópolis (São Paulo) e a Escola Paulo Freire, com painel administrativo para editar textos, imagens, galeria e curiosidades sem mexer no código.

**Stack:** Python 3.12+ · FastAPI · Jinja2 · Alpine.js · Tailwind CSS · SQLite · SQLAlchemy · Uvicorn

---

## 1. Estrutura

```
paraisopolis-site/
├── run.py                  # inicia o Uvicorn (lê o .env)
├── manage.py               # tarefas: python manage.py set_admin_password
├── requirements.txt
├── .env.example            # modelo de configuração (copie para .env)
├── app/
│   ├── main.py             # aplicação FastAPI, cabeçalhos de segurança, 404
│   ├── config.py           # variáveis de ambiente
│   ├── database.py         # engine SQLite (WAL) e sessões SQLAlchemy
│   ├── models.py           # Content, GalleryItem, Curiosity, AdminUser
│   ├── security.py         # bcrypt, CSRF, sessão de administrador
│   ├── validation.py       # validação de textos e URLs
│   ├── content_defaults.py # TEXTOS PADRÃO e categorias (edite aqui o ponto de partida)
│   ├── templating.py       # Jinja2, menu e globais
│   ├── routes/
│   │   ├── public.py       # páginas, robots.txt, sitemap.xml
│   │   └── admin.py        # login, painel, CRUD de galeria e curiosidades
│   ├── services/
│   │   ├── content.py      # leitura de conteúdo e validação de senha
│   │   └── seed.py         # cria dados iniciais sem sobrescrever edições
│   ├── templates/          # Jinja2: base, páginas, partials, admin/
│   └── static/
│       ├── css/app.css     # animações, efeitos e responsividade
│       └── js/app.js       # revelação, parallax, 3D, progresso e Alpine.js
├── deploy/                 # systemd, Nginx, backup do SQLite, instalação na VPS
├── tests/                  # testes de fumaça (pytest)
└── data/                   # banco SQLite (criado automaticamente, fora do Git)
```

## 2. Rodar localmente

Requisitos: Python 3.12 ou superior.

```bash
cd paraisopolis-site
python3.12 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# edite .env: defina SECRET_KEY e ADMIN_PASSWORD (12+ caracteres)
# para desenvolvimento, você também pode usar DEBUG=true

python run.py
```

Acesse:
- Site: http://127.0.0.1:8000
- Painel: http://127.0.0.1:8000/admin

Gere uma chave secreta com:
```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

Para trocar a senha do administrador a qualquer momento:
```bash
python manage.py set_admin_password
```

## 3. Painel administrativo (/admin)

Protegido por login com senha em hash bcrypt, sessão assinada, proteção CSRF em todos os formulários e limite de 5 tentativas de login a cada 15 minutos por IP. O painel tem três abas:

- **Conteúdo:** títulos, textos, links, imagens (por URL), descrição para buscadores e fontes.
- **Galeria:** adicionar imagens com legenda e categoria, publicar ou ocultar, remover.
- **Curiosidades:** adicionar cards (título, texto, **fonte obrigatória**), publicar ou ocultar, remover.

### Imagens
O painel recebe **endereços de imagem** (URL `https://…` ou caminho `/static/img/…`). Para usar arquivos próprios, coloque-os em `app/static/img/` e cadastre `/static/img/nome.jpg`. Enquanto uma imagem não for cadastrada, o site mostra um placeholder elegante, sem fotos aleatórias.

## 4. Conteúdo a revisar antes de publicar

O projeto **não inventa** fatos sobre a comunidade nem sobre a escola. Por isso:

- Trechos entre colchetes `[ ... ]` em `app/content_defaults.py` (e visíveis no painel) indicam informações a verificar ou preencher.
- **Escola Paulo Freire:** apresentação, endereço, etapas de ensino, professores, alunos e estrutura devem vir da própria escola. Nada foi inventado.
- **Dados e datas:** insira apenas marcos históricos e números com fonte (IBGE, Prefeitura de São Paulo, pesquisas acadêmicas, a própria escola). O campo "Fontes" do painel é exibido no rodapé.
- **Curiosidades iniciais:** marcadas como "A confirmar". Substitua ou confirme cada uma com a fonte indicada.
- **Citação de Paulo Freire:** confirme a redação exata na edição de *Pedagogia do Oprimido* que a equipe utilizar.
- **Imagens:** use somente fotos que a equipe tenha direito de usar, com autorização de moradores e da escola (sobretudo de crianças). Não há imagens de terceiros no projeto. Dê crédito ao autor sempre que possível, na legenda.

## 5. SEO, acessibilidade e responsividade

- Meta description, Open Graph, Twitter Card e `canonical` em cada página.
- `/sitemap.xml` e `/robots.txt` (o painel está em `Disallow`).
- HTML semântico, `lang="pt-BR"`, link para pular ao conteúdo, foco visível, textos alternativos e suporte a `prefers-reduced-motion`.
- Imagens com `loading="lazy"`; a imagem do topo tem prioridade.
- Menu móvel próprio; efeitos 3D desligados em telas pequenas para preservar a bateria e a fluidez.

## 6. Deploy em VPS Linux (Ubuntu/Debian)

Exemplo com o projeto em `/srv/paraisopolis/app`.

**1. Copiar o projeto**
```bash
sudo mkdir -p /srv/paraisopolis && sudo chown $USER /srv/paraisopolis
scp -r paraisopolis-site/ usuario@servidor:/srv/paraisopolis/app
```

**2. Instalar dependências do sistema e do projeto**
```bash
cd /srv/paraisopolis/app
sudo bash deploy/setup_vps.sh
```

**3. Configurar o `.env`** (use valores reais, nunca os de exemplo)
```bash
sudo -u www-data nano /srv/paraisopolis/app/.env
# SITE_URL=https://seu-dominio
# SECRET_KEY=<gerado com secrets.token_urlsafe(64)>
# ADMIN_PASSWORD=<12+ caracteres, ou defina depois com manage.py>
# SESSION_HTTPS_ONLY=true
# DEBUG=false
# WORKERS=2
```

**4. Criar o administrador e iniciar**
```bash
cd /srv/paraisopolis/app
sudo -u www-data /srv/paraisopolis/venv/bin/python manage.py set_admin_password
sudo systemctl start paraisopolis
sudo systemctl status paraisopolis
curl -I http://127.0.0.1:8000/
```

**5. Nginx**
```bash
sudo cp deploy/nginx.conf /etc/nginx/sites-available/paraisopolis
sudo cp deploy/nginx-proxy-snippet.conf /etc/nginx/snippets/paraisopolis-proxy.conf
sudo ln -s /etc/nginx/sites-available/paraisopolis /etc/nginx/sites-enabled/
# Troque o domínio no arquivo antes de continuar
sudo nginx -t && sudo systemctl reload nginx
```

**6. HTTPS com Let's Encrypt**
```bash
sudo certbot --nginx -d paraisopolis.exemplo.org -d www.paraisopolis.exemplo.org
sudo certbot renew --dry-run
```
O Certbot renova o certificado automaticamente via timer do sistema.

**7. Backup do SQLite**
```bash
sudo apt-get install -y sqlite3
sudo chmod +x /srv/paraisopolis/app/deploy/backup_sqlite.sh
sudo -u www-data /srv/paraisopolis/app/deploy/backup_sqlite.sh   # teste manual
sudo crontab -e
# Adicione: 0 3 * * * /srv/paraisopolis/app/deploy/backup_sqlite.sh >> /var/log/paraisopolis-backup.log 2>&1
```
Recomendação: copie também a pasta `backups/` para outro servidor ou armazenamento externo. Um backup guardado só no mesmo disco não protege contra falha do servidor.

**Atualizações:** copie os novos arquivos (sem o `.env` e sem `data/`), rode `pip install -r requirements.txt` no venv e `sudo systemctl restart paraisopolis`.

## 7. Testes

```bash
pip install -r requirements.txt
pytest -q
```

Os testes cobrem: páginas públicas com status 200, textos obrigatórios da home, título da seção da escola, 404 personalizado, robots/sitemap, proteção do painel, login inválido, login válido com edição de conteúdo e rejeição de URLs perigosas (`javascript:`, `//`, `ftp:`).

Checklist manual antes de publicar:
- [ ] Todas as páginas e menus (desktop e celular)
- [ ] Botões "Explorar Paraisópolis" e "Conhecer a Escola"
- [ ] Galeria: filtro, ampliação e navegação com setas e teclado (Esc fecha)
- [ ] Login do painel, edição de textos, adição e remoção de imagens e curiosidades
- [ ] Imagens carregam (sem links quebrados)
- [ ] Teste em Android, iPhone, tablet e computador

## 8. Limitações conhecidas e próximos passos

- **Tailwind e Alpine.js são carregados por CDN.** Funciona bem para começar. Para produção de alto tráfego, recomenda-se compilar o Tailwind (CLI ou `npm`) e hospedar o Alpine.js localmente em `app/static/`.
- **Limite de tentativas de login** fica em memória por processo. Com `WORKERS>1` o limite é aplicado por processo, e o Nginx também limita (`limit_req`). Para um limite global, use Redis.
- **Upload direto de arquivos** não está implementado: o painel aceita URLs. Isso mantém a VPS mais simples e segura. Upload pode ser adicionado depois com validação de tipo e tamanho.
- **SQLite** atende bem a um site de conteúdo com poucas escritas. Se o volume de edições crescer, migre a `DATABASE_URL` para PostgreSQL sem alterar o código (SQLAlchemy).
- **Idioma:** textos e interface em português brasileiro. Para outras línguas, ajuste `content_defaults.py` e os templates.
