"""Générateur de la maquette Restaurant Rolande (Condeissiat). Usage : python build.py <dossier-du-projet>
Contenus relevés le 03/12/2026 : restaurantrolande.com (logo, photos, menus, carte, à emporter, gîtes, horaires, histoire), fiche Google (avis). Rien d'inventé.
Photos de banque d'images du site (mariage, anniversaire, séminaire, cocktail) écartées."""
import os
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
A = 'assets/'
PH = A + 'ph/'
V = 2  # cache : incrémenter à chaque changement de CSS ou JS
TEL, TELH = '04 74 51 43 08', 'tel:0474514308'
MAIL = 'contact.condeiss@gmail.com'
ADR = ('26 route de la Bresse', '01400 Condeissiat')
IG = 'https://www.instagram.com/restaurant_rolande/'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Restaurant+Rolande+Condeissiat'
NAV = [('menus.html', 'Menus'), ('gites.html', 'Gîtes'), ('evenements.html', 'Évènements'), ('venir.html', 'Horaires')]


def pill(t, href, cls='', arrow='↗', ext=False):
    x = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="pill {cls}" href="{href}"{x}><span class="r"><span>{t}</span><span>{t}</span></span><b>{arrow}</b></a>'


def tile(f, cls='', alt='', par=None, lazy=True):
    p = f' data-par="{par}" style="height:118%;width:100%"' if par else ''
    return f'<figure class="tile {cls}"><img src="{PH}{f}.webp" alt="{alt}"{p}{" loading=lazy" if lazy else ""}></figure>'


def k(t, m='1.4rem'):
    return f'<span class="micro mute" style="display:block;margin-bottom:{m}">{t}</span>'


def logo(cls=''):
    return f'<span class="lgo {cls}" aria-hidden="true"><img src="{A}logo.png" alt=""></span>'


def head(title, desc, cur):
    def a(h, t, cls=''):
        return f'<a href="{h}"{" class="+cls if cls else ""}{" aria-current=page" if h == cur else ""}>{t}</a>'
    items = a('index.html', 'Accueil') + ''.join(a(h, t) for h, t in NAV) + a(TELH, 'Appeler', 'hl')
    return f'''<!doctype html>
<html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta name="theme-color" content="#2b0d0b">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="{A}logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500;600;700&family=Great+Vibes&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}style.css?v={V}">
</head><body>
<div id="bar"></div>
<header class="top">
<a class="logo" href="index.html" aria-label="Restaurant Rolande, accueil">{logo()}</a>
<nav class="nav" aria-label="Navigation principale"><button class="stop" type="button" aria-label="Fermer le menu"><span>MENU</span></button>{items}</nav>
<span class="side"><span class="open micro" data-open aria-live="polite"></span><a class="tel" href="{TELH}" aria-label="Appeler le {TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/></svg><span>{TEL}</span></a></span>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</header>
<main>'''


def foot():
    return f'''</main>
<footer><div class="wrap"><div class="fg">
<div>{logo('big')}<p>Cuisine traditionnelle à Condeissiat, depuis 1973. Restaurant, traiteur, gîtes et épicerie.</p></div>
<div><h4 class="micro">La maison</h4><ul><li><a href="menus.html">Menus et carte</a></li><li><a href="menus.html#emporter">À emporter</a></li><li><a href="gites.html">Les gîtes</a></li><li><a href="evenements.html">Évènements</a></li></ul></div>
<div><h4 class="micro">Contact</h4><ul><li><a href="{TELH}">{TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="{IG}" target="_blank" rel="noopener">Instagram</a></li></ul></div>
<div><h4 class="micro">Nous trouver</h4><ul><li>{ADR[0]}</li><li>{ADR[1]}</li><li><a href="venir.html">Horaires</a></li></ul></div>
</div></div>
<div class="fw" aria-hidden="true">ROLANDE</div>
<div class="fb micro"><span class="pad">© Restaurant Rolande</span><span class="pad">Maquette de site · Le Génie Numérique</span></div></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="{A}main.js?v={V}"></script></body></html>'''


def cta(t='Une table <em>chez Rolande</em> ?'):
    return f'''<section class="sec cta"><div class="wrap">{k('Le soir, uniquement sur réservation', '1.6rem')}<h2 class="sp">{t}</h2>
<div class="row rv">{pill('Réserver par téléphone', TELH, 'blue')}{pill('Voir les menus', 'menus.html', 'ghost')}</div></div></section>'''


def pagehead(crumb, h1, lead, img, img2):
    return f'''<section class="ph"><div class="wrap"><div class="crumb micro"><a href="index.html">Accueil</a> / {crumb}</div><h1 class="sp">{h1}</h1><p class="lead rv">{lead}</p></div>{tile(img, lazy=False)}{tile(img2, 'small', lazy=False)}</section>'''


def hor(rows):
    return '<div class="hor">' + ''.join(f'<span><b>{j}</b> · {h}</span>' for j, h in rows) + '</div>'


HIVER = hor([('Mercredi au dimanche', '12 h 15 – 14 h'), ('Vendredi et samedi soir', '19 h 30 – 21 h, sur réservation'), ('Lundi et mardi', 'fermé')])
ETE = hor([('Mardi au dimanche', '12 h 15 – 14 h'), ('Vendredi et samedi soir', '19 h 30 – 21 h, sur réservation'), ('Lundi', 'fermé')])
FB = 'Fromage blanc, crème d’Étrez ou coulis de fruits rouges'
PL = 'Poulet fermier à la crème d’Étrez (morilles + 10 €)'
MENUS = [
    ('Menu du Chef', '34 €', [('Entrée', ['Saumon gravlax maison', 'Assiette de jambon cuit au torchon']), ('Plat', ['Quenelle gratinée sauce forestière', 'Souris d’agneau confite, jus corsé au thym et aromates']), ('Pour finir', ['Fromages affinés', FB, 'Douceur au choix'])]),
    ('Menu Dombiste', '44 €', [('Entrée', ['Salade du marché', 'Terrine de la maison']), ('Plat', ['Grenouilles fraîches persillées', 'Carpillettes']), ('Pour finir', ['Fromages affinés', FB, 'Douceur au choix'])]),
    ('Menu du Terroir', '46 €', [('Entrée', ['Goujonnettes de carpe', 'Saumon gravlax maison', 'Foie gras de canard du chef et brioche aux céréales (+ 5 €)']), ('Plat', ['Grenouilles fraîches persillées (+ 5 €)', PL, 'Poisson selon arrivage, épices douces, saveur citronnée']), ('Fromage et dessert', ['Ronde des fromages', 'Douceur au choix'])]),
    ('Menu Bressan', '54 €', [('Entrée', ['Grenouilles fraîches persillées']), ('Plat', [PL]), ('Fromage et dessert', ['Ronde des fromages', 'Douceur au choix'])]),
]
CARTE = [
    ('Entrées', [('Foie gras de canard du chef et brioche aux céréales', '26 €'), ('Assiette de jambon cuit au torchon', '14 €'), ('Salade bressane (poulet, tomates, croûtons, œuf poché et persil)', '15 €'), ('Omelette aux fines herbes et sa verdure', '12 €'), ('Saumon gravlax maison', '25 €')]),
    ('Poissons', [('Grenouilles fraîches persillées', '30 €'), ('Quenelle gratinée sauce forestière', '18 €'), ('Filet de sandre, épices douces et huile d’olive', '24 €'), ('Filet de poisson, épices douces, saveur citronnée (selon arrivage)', '28 €'), ('Douzaine d’escargots de Bourgogne', '21 €'), ('Goujonnettes de carpe', '20 €'), ('Carpillettes', '25 €')]),
    ('Viandes', [('Magret de canard, sauce griotte et romarin', '25 €'), ('Poulet fermier grillé aux herbes (25 min de préparation)', '22 €'), ('Poulet fermier à la crème d’Étrez', '26 €'), ('Poulet fermier aux morilles', '35 €'), ('Tournedos de bœuf poêlé', '34 €'), ('Tournedos de bœuf aux morilles', '37 €')]),
    ('Fromages et desserts', [('Plateau de fromages affinés', '12 €'), ('Fromage blanc à la crème d’Étrez ou coulis de fruits rouges', '7 €'), ('Desserts', '9 €')]),
]
AVIS = [('Em', 'Août 2026', 'Très bon restaurant traditionnel. À goûter impérativement : les cuisses de grenouilles !'),
        ('Orlane', 'Novembre 2026', 'Un accueil particulièrement chaleureux, un excellent repas et un agréable moment passé dans ce restaurant.'),
        ('Sylvie', 'Septembre 2026', 'Du personnel super sympa, des grenouilles trop bonnes et un cadre magnifique...'),
        ('Béatrice', 'Mars 2026', 'L’accueil et le service sont professionnels et efficaces. Le chariot de fromages extraordinaire.'),
        ('Anne-Claire', 'Juillet 2026', 'Accueil chaleureux par les propriétaires dans un cadre très fleuri. […] Un chariot de fromage incroyable.'),
        ('Bernard', 'Novembre 2026', 'Sortie en groupe tout était parfait les personnes du service sont d’une grande gentillesse et d’une grande efficacité.')]


def menu(n, p, parts, intro='<p>Mise en bouche</p>'):
    return f'<div class="menu rv"><h3>{n}</h3><b>{p}</b>{intro}' + ''.join(f'<h4>{t}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in its) + '</ul>' for t, its in parts) + '</div>'


def dishes(data):
    tabs = ''.join(f'<button{" class=on" if i == 0 else ""} data-f="{c}">{c}</button>' for i, (c, _) in enumerate(data))
    rows = ''.join(f'<div class="dish{"" if c == data[0][0] else " hide"}" data-c="{c}"><h3>{n}</h3><b>{p}</b></div>' for c, its in data for n, p in its)
    return f'<div class="flt" data-t=".dish">{tabs}</div><div class="dishes">{rows}</div>'


def pages():
    P = {}
    ht = ''.join(f'<figure class="tile {c}"><div class="fl"><div class="in"><img src="{PH}{f}.webp" alt=""></div></div></figure>' for c, f in
                 [('t1', 'facade'), ('t2', 'terrasse-fleurs'), ('t3', 'piece-montee'), ('t4', 'salle'), ('t5', 'deudeuche'), ('t6', 'bar'), ('t7', 'soiree')])
    stack = ''.join(tile(f) for f in ['deudeuche', 'bar', 'terrasse', 'plateau', 'vitrine', 'terrasse-fleurs', 'table-bar', 'piece-montee'])
    wi = ['facade', 'salle', 'piece-montee', 'cour', 'bar', 'facade-fleurie', 'reception', 'vitrine', 'terrasse-fleurs', 'plateau', 'epicerie', 'soiree', 'deudeuche', 'table-bar', 'cour-olivier', 'buffet', 'terrasse']
    wall = ''.join(tile(wi[(i * 5) % len(wi)]) for i in range(54))
    items = [('menus.html', '01', 'La table', 'Grenouilles fraîches, poulet à la crème d’Étrez.', 'table-bar', 'Menus dès 34 €'),
             ('gites.html', '02', 'Les gîtes', 'Jusqu’à 20 couchages, à Condeissiat.', 'gite', 'Dès 35 €'),
             ('evenements.html', '03', 'Les fêtes', 'Mariage, anniversaire, séminaire, cocktail.', 'reception', 'Jusqu’à 200 personnes'),
             ('menus.html#emporter', '04', 'Le traiteur', 'À emporter ou livré, et l’épicerie du village.', 'epicerie', 'Menus dès 16,50 €')]
    pl = ''.join(f'<a href="{h}"><span class="micro mute">{n}</span><span class="nm">{t}</span><span class="d">{d}<b>{b}</b></span></a>' for h, n, t, d, _, b in items)
    prev = ''.join(tile(it[4], 'on' if i == 0 else '') for i, it in enumerate(items))
    track = ''.join(f'<figure class="tile"><img src="{PH}{f}.webp" alt="{l}" loading="lazy"><span class="tag">{l}</span></figure>' for f, l in
                    [('facade-fleurie', 'La façade fleurie'), ('cour', 'La cour'), ('salle', 'La salle'), ('reception', 'Une grande tablée'), ('facade', 'La maison'), ('epicerie', 'L’épicerie')])
    mq = ''.join(f'<span>{x}</span>' for x in ['Grenouilles fraîches', 'Depuis 1973', 'Terrasse fleurie', 'Gîtes', 'Traiteur', 'Épicerie'] * 2)
    avis = '<div class="avis">' + ''.join(f'<blockquote class="rv"><p>« {t} »</p><cite class="micro mute">{n} · avis Google · {d}</cite></blockquote>' for n, d, t in AVIS) + '</div>'
    saisons = f'''<div class="saison" data-saison="hiver"><h3>D’octobre à avril</h3>{HIVER}</div><div class="saison" data-saison="ete"><h3>De mai à septembre</h3>{ETE}</div>'''
    P['index.html'] = head('Restaurant Rolande — Cuisine traditionnelle à Condeissiat', f'Restaurant Rolande à Condeissiat, depuis 1973 : grenouilles fraîches, menus, terrasse fleurie, gîtes, salle de réception et traiteur. {TEL}.', 'index.html') + f'''
<section class="hero">
<div class="cap micro c1"><b>Depuis 1973</b>cuisine traditionnelle</div>
<div class="cap micro c2"><b>Condeissiat</b>route de la Bresse</div>
<div class="cap micro c3"><b>Restaurant</b>traiteur, gîtes, épicerie</div>
<div class="go">{pill('Réserver', TELH)}</div>
{ht}
<p class="para">Des grenouilles fraîches, des fleurs partout.</p>
<h1 class="word">ROLANDE</h1>
</section>
<div class="mq" aria-hidden="true"><div>{mq}</div></div>
<section class="sec"><div class="wrap split"><div>{k('Nos jours d’ouverture')}<h2 class="sp">Ouvert <em>aujourd’hui&nbsp;?</em></h2>
<p class="rv" style="margin:1.6rem 0"><span class="open micro" data-open></span></p>
<p class="lead rv" style="margin-bottom:2rem">Le menu du jour à 18 €, café compris, est servi du mercredi au vendredi, le midi, hors jours fériés. Le lundi : groupes sur réservation.</p>{pill('Voir les menus', 'menus.html', 'blue')}</div><div class="rv">{saisons}</div></div></section>
<section class="story"><span class="micro mute m3">Notre histoire</span>
<h2><span class="w">Une</span> <span class="w">maison</span> <span class="w">ouverte</span> <span class="w"><em>en</em></span> <span class="w"><em>1973</em></span></h2>
<div class="stack">{stack}</div>
<p class="micro mute m1">La cuisine, l’accueil et les décorations florales.</p></section>
<section class="wall"><div class="grid">{wall}</div><div class="mid"><span class="micro mute">Restaurant · traiteur · gîtes · épicerie</span><h2>Toute <em>la maison</em></h2>{pill('Voir les menus', 'menus.html', 'blue')}</div></section>
<section class="sec" id="services"><div class="wrap">{k('À table, et plus')}<h2 class="sp" style="margin-bottom:clamp(2rem,5vw,4rem)">Qu’est-ce qui <em>vous amène ?</em></h2>
<div class="plist">{pl}</div></div><div class="prev">{prev}</div></section>
<section class="hz"><div class="pin"><div class="wrap top2"><div>{k('En images', '1.2rem')}<h2>Chez <em>Rolande</em></h2></div>{pill('Horaires et accès', 'venir.html')}</div>
<div class="track">{track}</div></div></section>
<section class="sec"><div class="wrap">{k('Ce qu’en disent nos clients')}<h2 class="sp">On en parle <em>encore</em></h2>
<div class="cnt rv"><div><b data-to="731">0</b><span>avis Google, note de 4,3 sur 5</span></div><div><b data-to="200">0</b><span>personnes au maximum en réception</span></div><div><b data-to="20">0</b><span>couchages dans les gîtes</span></div></div>
<p class="note" style="margin:1.4rem 0 3rem">Chiffres relevés le 03/12/2026, à confirmer avec le restaurant.</p>{avis}<p class="note">Extraits d’avis Google publiés.</p></div></section>
{cta()}''' + foot()

    enf = menu('Le Bambino', '15 €', [('Au choix', ['Steak haché ou poulet rôti', 'Frites ou légumes', 'Une douceur sucrée', '1 boisson'])], '') + menu('Le petit Gastronome', '24 €', [('Au menu', ['Grenouilles fraîches persillées', 'Frites ou légumes', 'Une douceur sucrée', '1 boisson'])], '')
    emp = menu('Menu du jour', '16,50 €', [('À emporter', ['Entrée', 'Plat', 'Fromage ou dessert'])], '<p>Selon arrivages, nous consulter</p>') + menu('Menu à 25 €', '25 €', [('À emporter', ['Terrine forestière maison', 'Poulet à la crème d’Étrez et gratin dauphinois', 'Moelleux au chocolat'])], '') + menu('Menu à 35 €', '35 €', [('À emporter', ['Assiette de jambon blanc maison', 'Grenouilles fraîches persillées et gratin dauphinois', 'Moelleux au chocolat'])], '')
    P['menus.html'] = head('Menus et carte — Restaurant Rolande, Condeissiat', 'Menu du jour à 18 €, menus à 34, 44, 46 et 54 €, grenouilles fraîches persillées, carte, menus enfants et plats à emporter.', 'menus.html') + pagehead('Menus', 'Les <em>menus</em>', 'Menu du jour à 18 € du mercredi au vendredi, le midi, hors jours fériés : entrée, plat, ronde des fromages, dessert, café.', 'table-bar', 'plateau') + f'''
<section class="sec"><div class="wrap">{k('À table', '1.2rem')}<h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Quatre <em>menus</em></h2><div class="menus m4">{''.join(menu(*m) for m in MENUS)}</div><p class="note">Tous nos plats sont accompagnés de gratin dauphinois et légumes de saison.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">{k('Selon votre envie', '1.2rem')}<h2 class="sp">À la <em>carte</em></h2>{dishes(CARTE)}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">{k('De 0 à 12 ans', '1.2rem')}<h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Petits <em>gourmands</em></h2><div class="split">{enf}</div></div></section>
<section class="sec" id="emporter" style="padding-top:0"><div class="wrap">{k('Particuliers et professionnels', '1.2rem')}<h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">À emporter <em>ou livré</em></h2><div class="menus m3">{emp}</div>
<ul class="checks rv" style="margin-top:2.4rem"><li><span><b>À emporter</b>, sans minimum : 7 j/7 à midi, et du mercredi au samedi soir.</span></li><li><span><b>Livré gratuitement</b> à partir de 10 personnes, dans un rayon de 15 km.</span></li><li><span><b>Formules sur mesure</b>, sur demande.</span></li></ul>
<p class="note">Menus et prix relevés sur le site du restaurant le 03/12/2026, à confirmer.</p></div></section>''' + cta() + foot()

    g = ''.join(f'<div class="gite rv">{tile(f, alt=n)}<h3>{n}</h3><p>À partir de {p}</p></div>' for f, n, p in [('gite', 'Gîte de Condeiss', '50 €'), ('petite-maison', 'La petite Maison mitoyenne', '40 €'), ('studio', 'Le Studio', '35 €')])
    P['gites.html'] = head('Les gîtes — Restaurant Rolande, Condeissiat', 'Trois gîtes à Condeissiat, jusqu’à 20 couchages : Gîte de Condeiss, petite Maison mitoyenne, Studio.', 'gites.html') + pagehead('Gîtes', 'Restez <em>dormir</em>', 'Des gîtes à la location, pour une capacité maximum de 20 couchages.', 'petite-maison', 'gite') + f'''
<section class="sec"><div class="wrap">{k('Nos hébergements', '1.2rem')}<h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Trois <em>adresses</em></h2><div class="gites">{g}</div><p class="note">Tarifs relevés sur le site du restaurant, à confirmer, comme la photo de chaque gîte.</p></div></section>''' + cta('On vous garde <em>un gîte&nbsp;?</em>') + foot()

    P['evenements.html'] = head('Évènements — Restaurant Rolande, Condeissiat', 'Salle de réception à Condeissiat, jusqu’à 200 personnes : anniversaire, mariage, séminaire, cocktail.', 'evenements.html') + pagehead('Évènements', 'Faites <em>la fête</em>', 'Une salle de réception pour vos évènements, jusqu’à 200 personnes.', 'soiree', 'piece-montee') + f'''
<section class="sec"><div class="wrap fin"><div>{k('Votre date', '1.2rem')}<h2 class="sp">Grandes <em>tablées</em></h2>
<ul class="checks rv" style="margin:2rem 0"><li><span><b>Mariage</b> et anniversaire.</span></li><li><span><b>Séminaire</b> et repas d’entreprise.</span></li><li><span><b>Cocktail</b> et buffet.</span></li></ul>{pill('Demander une date', TELH, 'blue')}</div>{tile('reception', par=8, alt='Grande table dressée sous la serre')}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="gites">{''.join('<div class="gite rv">' + tile(f, alt=a) + '</div>' for f, a in [('buffet', 'Buffet dressé'), ('fleurs', 'Fleurs et verres au logo de la maison'), ('cour-olivier', 'La cour et son olivier')])}</div></div></section>''' + cta('Parlons de <em>votre fête</em>') + foot()

    P['venir.html'] = head('Horaires et accès — Restaurant Rolande', f'Restaurant Rolande, {ADR[0]}, {ADR[1]}. Horaires d’hiver et d’été, réservation au {TEL}.', 'venir.html') + pagehead('Horaires', 'On vous <em>attend</em>', 'Route de la Bresse, à Condeissiat. Le soir, uniquement sur réservation.', 'deudeuche', 'facade') + f'''
<section class="sec"><div class="wrap split"><div>{k('Réserver', '1.2rem')}<h2 class="sp">Un appel <em>suffit</em></h2>
<div class="contactline rv" style="margin-top:2rem"><a href="{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
<p class="lead rv" style="margin-top:1.6rem">{ADR[0]}<br>{ADR[1]}</p>
<div class="row rv" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:2rem">{pill('Itinéraire', MAPS, 'blue', ext=True)}{pill('Instagram', IG, 'ghost', ext=True)}</div></div>
<div class="rv">{k('Horaires', '1.2rem')}{saisons}<span class="open micro" data-open></span><p class="note">Horaires du site du restaurant, à confirmer.</p></div></div></section>''' + cta() + foot()
    return P


for n, v in pages().items():
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(v)
print('ok')
