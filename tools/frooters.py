"""Baut die drei Unterseiten von Frooters: Produkte, Über Frooters, Nachhaltigkeit.
Die Inhalte stammen von der alten Seite frooters.de (Stand 09.12.2026), gekürzt und neu geordnet.
Nicht übernommen: Gesundheitsversprechen aus dem Superfood-Text, alte Meldungen von 2018, Franchise-Anfragen.
Aufruf: python tools/frooters.py   (danach python tools/stand.py)"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent

SEITEN = [('frooters.html', 'Überblick'), ('frooters-produkte.html', 'Produkte'), ('frooters-geschichte.html', 'Über Frooters'), ('frooters-nachhaltigkeit.html', 'Nachhaltigkeit')]

def wegweiser(aktiv):
    links = ''.join(f'<a href="{d}"{" aria-current=" + chr(34) + "page" + chr(34) if d == aktiv else ""}>{n}</a>' for d, n in SEITEN)
    return f'<nav class="fsub" aria-label="Frooters"><span>Frooters</span>{links}<a href="frooters.html#orte">Standorte</a></nav>'

KOPF = '''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#131313">
<title>%TITEL% (inoffizieller Entwurf)</title>
<meta name="description" content="Inoffizieller Entwurf: %BESCHR%">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/hanken.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/base.css">
<link rel="stylesheet" href="css/welt.css">
<link rel="stylesheet" href="css/frooters.css">
</head>
<body data-world="frooters">
<header class="wbar">
  <a class="wback" href="frooters.html"><i>←</i> Frooters</a>
  <nav class="wnav" aria-label="Genusswelten"><a href="frooters.html" aria-current="true">Frooters</a><a href="picknick.html">Pick Nick</a><a href="bowlers.html">Bowlers</a><a href="nyd.html">Café nyd</a></nav>
</header>

<main>
'''

FUSS = '''</main>

<footer class="foot">
  <p><b>Inoffizieller Entwurf</b> von Leon Oßendorf für die Genussmanufaktur GmbH &amp; Co. KG. Nicht öffentlich, nicht von Suchmaschinen erfasst.</p>
  <p>Texte, Fotos und Logo: Frooters. <a href="https://www.frooters.de/impressum/" target="_blank" rel="noopener">Impressum der Genussmanufaktur</a></p>
</footer>
<div class="flag">Inoffizieller Entwurf · nicht öffentlich</div>
<script type="module" src="js/welt.js"></script>
</body>
</html>
'''

def hero(kicker, h1, lead, bild, alt, knoepfe):
    return f'''  <section class="fh">
    <p class="kicker"><a href="frooters.html">Frooters</a> · {kicker}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="wh-btns">{knoepfe}</div>
    <figure class="fband"><img src="assets/img/frooters/mehr/{bild}" alt="{alt}" width="1920" height="550" fetchpriority="high"></figure>
  </section>
'''

def schluss(kicker, h2, sub, knopf, ziel, klein):
    return f'''  <section class="gate fclose">
    <img src="assets/img/frooters/bubble-hero-2200.webp" srcset="assets/img/frooters/bubble-hero-1100.webp 1100w, assets/img/frooters/bubble-hero-2200.webp 2200w" sizes="100vw" alt="" width="2200" height="1238" loading="lazy" decoding="async">
    <div class="gate-in">
      <p class="kicker">{kicker}</p>
      <h2>{h2}</h2>
      <p class="sub">{sub}</p>
      <a class="gate-go" href="{ziel}"><i>→</i>{knopf}</a>
      <small>{klein}</small>
    </div>
  </section>
'''

def karte(bild, alt, name, klein, titel, text):
    return f'<button class="pc" aria-expanded="false"><img src="assets/img/frooters/{bild}" alt="{alt}" width="720" height="1280" loading="lazy" decoding="async"><span class="pc-name"><i>+</i>{name}</span><span class="pc-more"><small>{klein}</small><b>{titel}</b><span>{text}</span></span></button>'

# ---------------------------------------------------------------- Produkte
produkte = KOPF.replace('%TITEL%', 'Frooters · Produkte').replace('%BESCHR%', 'Frozen Yogurt, Smoothies, Säfte und Superfoods bei Frooters, dazu Waffeln.') + hero(
    'Produkte', 'Du hast die Wahl.<br>Du hast die Fantasie.',
    'Bei Frooters dreht sich alles um Obst: Frozen Yogurt, Smoothies, frisch gepresste Säfte und Obstsalate. Dazu Waffeln, Quark und Kaffee. Fruchtig frische Snacks für zwischendurch.',
    'smoothies-breit.webp', 'Smoothies in vielen Farben neben frischem Obst',
    '<a class="btn light" href="#froyo">Frozen Yogurt ↓</a><a class="btn ghost" href="#smoothies">Smoothies</a><a class="btn ghost" href="#superfoods">Superfoods</a><a class="btn ghost" href="#waffeln">Waffeln</a>') + wegweiser('frooters-produkte.html') + '''
  <section class="ws" id="froyo">
    <div class="wsplit oben">
      <div class="ft">
        <p class="kicker reveal">Frozen Yogurt</p>
        <h2 class="split"><span class="line">Eine Sorte.</span><span class="line">Tausend Becher.</span></h2>
        <p class="gross reveal" style="margin-top:26px">„Welche Sorten haben Sie denn?“ Das fragen uns viele. Die Antwort ist immer dieselbe: Frozen Yogurt Natur.</p>
        <p class="reveal">Ohne künstliche Zusatzstoffe, Aromen und Farbstoffe. Dafür mit echtem Joghurtgeschmack: cremig, mild und ein bisschen säuerlich. Eintönig wird das nie, denn den Rest bestimmst du.</p>
        <ol class="fsteps reveal">
          <li><span><b>Becher wählen</b>Es gibt drei Größen. Du zahlst vorab und legst los.</span></li>
          <li><span><b>Selbst zapfen</b>So viel Frozen Yogurt, wie du möchtest, direkt aus der Maschine.</span></li>
          <li><span><b>Obendrauf, was du magst</b>Frisches Obst, Saucen und Naschereien. So viel, wie der Becher einmal trägt. Schichten ist erlaubt.</span></li>
        </ol>
        <p class="reveal">Nur eins geht nicht: den Becher noch einmal füllen, ohne neu zu zahlen.</p>
        <p class="tipp reveal">Unser Tipp: Frozen Yogurt mit der hausgemachten Erdbeersauce.</p>
      </div>
      <figure class="hoch reveal"><img src="assets/img/frooters/theke/frozenyoghurt.webp" alt="Frozen Yogurt in Waffelschalen mit Obst und Toppings" width="720" height="1280" loading="lazy" decoding="async"></figure>
    </div>
  </section>

  <section class="ws hell" id="smoothies">
    <div class="wsplit oben">
      <figure class="hoch reveal"><img src="assets/img/frooters/theke/smoothie_gruen.webp" alt="Grüne Smoothies mit Spinat, Apfel und Gurke" width="720" height="1280" loading="lazy" decoding="async"></figure>
      <div class="ft">
        <p class="kicker reveal">Smoothies &amp; Säfte</p>
        <h2 class="split"><span class="line">Frisch gemixt.</span><span class="line">Frisch gepresst.</span></h2>
        <p class="gross reveal" style="margin-top:26px">Smoothies aus ganzen Früchten, Säfte direkt aus der Presse. Die Farbe kommt nur vom Obst.</p>
        <h3 class="reveal">Der Grüne</h3>
        <p class="reveal">„Ist das Kiwi?“ Das hören wir an der Theke am häufigsten. Nein: Das ist unser grüner Smoothie mit Spinat, Gurke und Avocado. Spinat im Saft? Ja. Wer einmal probiert, bleibt meistens dabei.</p>
        <p class="reveal">Gemüse, Frucht und Saft werden fein püriert und nicht erhitzt. Eine leckere Lösung für Tage, an denen Obst und Gemüse sonst zu kurz kommen.</p>
        <p class="tipp reveal">Unser Sommertipp: Avocado, Gurke, Mango, Minze und Apfel.</p>
      </div>
    </div>
  </section>

  <section class="ws" id="superfoods">
    <div class="wsplit oben">
      <div class="ft">
        <p class="kicker reveal">Superfoods</p>
        <h2 class="split"><span class="line">Kleine Extras</span><span class="line">für deinen Becher.</span></h2>
        <p class="gross reveal" style="margin-top:26px">Superfoods ist ein moderner Name für natürliche Lebensmittel, in denen besonders viel steckt.</p>
        <p class="reveal">Mit industriell hergestellten Nahrungsergänzungsmitteln hat das nichts zu tun. Bei uns kommen sie in den Smoothie, in den Quark oder auf den Obstsalat.</p>
        <ul class="wlist reveal">
          <li><b>Avocado</b>Cremig, mild und im Moment wohl das beliebteste Superfood.</li>
          <li><b>Chia-Samen</b>Winzig, aber voller Ballaststoffe. Gibt es auf Wunsch zu jedem Smoothie.</li>
          <li><b>Goji-Beeren</b>Die getrocknete Beere aus Asien. Passt in den Smoothie, zum Obstsalat oder in den Quarkbecher.</li>
          <li><b>Rote Bete</b>Ein Superfood von hier. Man muss nicht weit reisen, um eins zu finden.</li>
          <li><b>Ingwer</b>Scharf und frisch. Gibt es zu jedem Smoothie und jedem frisch gepressten Saft.</li>
        </ul>
      </div>
      <figure class="hoch reveal"><img src="assets/img/frooters/theke/goji_chia.webp" alt="Goji-Beeren und Chia-Samen" width="720" height="1280" loading="lazy" decoding="async"></figure>
    </div>
  </section>

  <section class="ws creme" id="waffeln">
    <div class="ft">
      <p class="kicker reveal">Waffeln</p>
      <h2 class="split"><span class="line">Warm, knusprig,</span><span class="line">wie bei Oma.</span></h2>
      <p class="gross reveal" style="margin-top:26px">Wir backen jede Waffel frisch, ganz klassisch im Herzcheneisen und nach Omas Rezept.</p>
      <p class="reveal">Als Stärkung nach dem Einkaufen, mit Freunden, mit der Familie oder in der Mittagspause. Das kommt obendrauf:</p>
      <ul class="ftags reveal"><li>Puderzucker</li><li>Zimtzucker</li><li>Nutella</li><li>Kirschen</li><li>Sahne</li><li>Kinderriegel</li></ul>
    </div>
    <div class="ftrio reveal">
      <img src="assets/img/frooters/theke/waffel_kirschen.webp" alt="Waffel mit heißen Kirschen und Sahne" width="720" height="1280" loading="lazy" decoding="async">
      <img src="assets/img/frooters/theke/waffel_nutella.webp" alt="Waffel mit Nutella und Kinderriegel" width="720" height="1280" loading="lazy" decoding="async">
      <img src="assets/img/frooters/mehr/waffel-hand.webp" alt="Gefüllte Waffel im roten Frooters-Becher in der Hand" width="720" height="1280" loading="lazy" decoding="async">
    </div>
    <div class="fduo" style="margin-top:clamp(34px,4.4vw,64px)">
      <div class="ft reveal">
        <h3>Die Frooters-Wundertüte</h3>
        <p>Eine frisch gebackene Herzchenwaffel in der Tüte. Du füllst sie selbst an der Topping-Theke: mit Früchten, Saucen und Leckereien und, wenn du magst, mit Frozen Yogurt. Alles, was die Tüte einmal trägt, ist im Preis drin.</p>
      </div>
      <div class="ft reveal">
        <h3>Dazu etwas Warmes</h3>
        <p>Kaffeespezialitäten, Tee und Kakao. Unsere warmen Getränke bereiten wir mit laktosefreier Milch zu. An kalten Tagen gibt es außerdem warmen Milchreis mit Kirschen oder Zimtzucker.</p>
      </div>
    </div>
  </section>

  <section class="ws" id="mehr">
    <div class="ws-head">
      <p class="kicker reveal">Und sonst</p>
      <h2 class="split"><span class="line">Da geht</span><span class="line">noch mehr.</span></h2>
      <p class="reveal">Tipp auf ein Bild und lies, was drin ist.</p>
    </div>
    <div class="pg">
      ''' + '\n      '.join([
    karte('mehr/eis-himbeer.webp', 'Eis am Stiel Himbeer-Joghurt', 'Eis am Stiel', 'Handgemacht', 'Himbeer-Joghurt', 'Unser Eis am Stiel machen wir von Hand. Hier mit Himbeeren und Joghurt.'),
    karte('mehr/eis-zitrone.webp', 'Eis am Stiel Zitrone-Joghurt', 'Zitrone-Joghurt', 'Handgemacht', 'Zitrone-Joghurt', 'Frisch und ein bisschen sauer. Das Eis für heiße Tage.'),
    karte('mehr/eis-erdbeer.webp', 'Eis am Stiel Erdbeere und Schokolade', 'Erdbeere &amp; Schoko', 'Handgemacht', 'Erdbeere &amp; Schokolade', 'Fruchtiges Erdbeereis und eins mit Schokolade drumherum.'),
    karte('mehr/eis-oreo.webp', 'Eis am Stiel mit Keksstücken', 'Eis mit Keks', 'Handgemacht', 'Mit Keksstücken', 'Cremiges Eis mit Keksstücken, in Schokolade getaucht.'),
    karte('theke/obstquark.webp', 'Obstquark mit frischen Früchten', 'Obstsalat &amp; Quark', 'Täglich frisch', 'Obstsalat &amp; Quark', 'Die Früchte schneiden wir jeden Morgen frisch. Quark und Pudding rühren wir nach traditionellen Rezepten an.'),
    karte('theke/milchreis.webp', 'Milchreis mit Himbeeren und Zimt', 'Milchreis', 'Wie früher', 'Milchreis', 'Cremig, mit Kirschen oder Zimtzucker. An kalten Tagen auch warm.'),
    karte('mehr/suppe.webp', 'Tomatensuppe mit Croutons', 'Suppen', 'Herzhaft', 'Suppen', 'Wenn es mal nichts Süßes sein soll: eine warme Suppe.'),
    karte('mehr/espresso.webp', 'Espresso mit Crema', 'Kaffee', 'Dazu', 'Kaffeespezialitäten', 'Vom Espresso bis zum Milchkaffee, auf Wunsch mit laktosefreier Milch.'),
]) + '''
    </div>
    <ul class="ftags reveal" style="margin-top:28px"><li>Auch vegan</li><li>Pudding</li><li>Frisch gepresste Säfte</li><li>Müslibecher</li><li>Bubble Waffle</li><li>Açaí-Bowl</li></ul>
    <p class="theke-mehr reveal"><a class="btn light" href="frooters.html#theke">Zurück zur Theke</a></p>
  </section>

''' + schluss('Lust bekommen?', 'Komm<br>vorbei.', 'Frooters gibt es in Ochtrup, Osnabrück und Oberhausen.', 'Zu den Standorten', 'frooters.html#orte',
              'Weiterlesen: <a href="frooters-geschichte.html">Über Frooters</a> · <a href="frooters-nachhaltigkeit.html">Nachhaltigkeit</a>') + FUSS

# ---------------------------------------------------------------- Über Frooters
geschichte = KOPF.replace('%TITEL%', 'Über Frooters · Von der Mode zum Wellness-Food').replace('%BESCHR%', 'Wie Frooters entstand, wofür es steht und welche Auszeichnungen es gab.') + hero(
    'Über Frooters', 'Von der Mode<br>zum Wellness-Food.',
    'Wie aus einer Studie über Mode die Idee für Frooters wurde. Und was wir mit unseren Läden erreichen wollen.',
    'laden-ochtrup.webp', 'Der Frooters-Laden im Designer Outlet Ochtrup',
    '<a class="btn light" href="#idee">Die Geschichte ↓</a><a class="btn ghost" href="https://www.youtube.com/watch?v=7GrXcb8mdpI" target="_blank" rel="noopener">Film ansehen ↗</a>') + wegweiser('frooters-geschichte.html') + '''
  <section class="ws" id="idee">
    <div class="ft">
      <p class="kicker reveal">Die Idee</p>
      <h2 class="split"><span class="line">Am Anfang stand</span><span class="line">eine Frage.</span></h2>
      <p class="gross reveal" style="margin-top:26px">Christian Kötterheinrich arbeitete viele Jahre in der Mode. 2010 machte er sich als Berater selbstständig.</p>
      <p class="reveal">Sein erstes Projekt war eine Studie. Ein Jahr lang ging es um die Frage, was sich Männer und Frauen von Mode und Passform wünschen. So gründlich hatte das vorher niemand untersucht.</p>
      <p class="reveal">Das Ergebnis überraschte: <b>Fashion, Food und Fun gehören zusammen.</b> Wer einkauft, will sich dabei auch etwas Gutes tun. Nur fehlte genau das. Die Befragten vermissten eine gesunde und schöne Alternative zu den bekannten Fast-Food-Angeboten.</p>
      <p class="reveal">Aus dieser Erkenntnis entstand das Wellness-Food-Konzept Frooters. 2011 gründete Christian Kötterheinrich dafür die Genussmanufaktur GmbH &amp; Co. KG.</p>
    </div>
    <ul class="fjahr reveal">
      <li><b>2010</b><span>Die Studie zu Mode und Passform beginnt.</span></li>
      <li><b>2011</b><span>Gründung der Genussmanufaktur. Frooters startet.</span></li>
      <li><b>2012</b><span>Retailer-Award für das innovativste Konzept (ECE).</span></li>
      <li><b>2013</b><span>Store of the Year (HDE).</span></li>
      <li><b>2014</b><span>Nominierung als Bahnhofsshop des Jahres (DB).</span></li>
      <li><b>2016</b><span>Pick Nick kommt dazu, der kleine Bruder von Frooters.</span></li>
    </ul>
    <p class="theke-mehr reveal"><a class="btn light" href="https://www.youtube.com/watch?v=7GrXcb8mdpI" target="_blank" rel="noopener">Den Frooters-Film ansehen ↗</a></p>
  </section>

  <section class="ws hell" id="philosophie">
    <div class="ws-head">
      <p class="kicker reveal">Wofür wir stehen</p>
      <h2 class="split"><span class="line">So einen Ort</span><span class="line">wollen wir schaffen.</span></h2>
    </div>
    <div class="fduo">
      <div class="reveal">
        <h3>Frooters ist …</h3>
        <ul class="wlist">
          <li>ein Ort zum Verweilen</li>
          <li>ein Ort, an dem ich willkommen bin</li>
          <li>ein Ort, an dem ich mir etwas Gutes gönne</li>
          <li>ein Ort für alle Sinne</li>
          <li>ein Treffpunkt für Freunde</li>
        </ul>
      </div>
      <div class="reveal">
        <h3>Unsere Produkte …</h3>
        <ul class="wlist">
          <li>sind mehr als etwas zum Löffeln oder Trinken</li>
          <li>werden zelebriert</li>
          <li>vermitteln ein Lebensgefühl</li>
          <li>lösen Wohlbefinden aus</li>
          <li>stellst du dir selbst zusammen</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="ws" id="qualitaet">
    <div class="ft">
      <p class="kicker reveal">Jeden Tag</p>
      <h2 class="split"><span class="line">Qualität,</span><span class="line">die schmeckt.</span></h2>
      <p class="gross reveal" style="margin-top:26px">Jeden Morgen bereiten wir die Zutaten für den neuen Tag vor.</p>
      <p class="reveal">Früchte werden frisch geschnitten. Süße, knusprige und exotische Toppings richten wir mit viel Liebe zum Detail an. Obstsalate, Quark und Pudding rühren wir nach traditionellen Rezepten an.</p>
    </div>
    <figure class="fband reveal"><img src="assets/img/frooters/mehr/waffel-praegung.webp" alt="Waffeln mit eingeprägtem Frooters-Schriftzug" width="1920" height="550" loading="lazy" decoding="async"></figure>
    <ul class="wlist reveal" style="margin-top:clamp(30px,4vw,56px);max-width:860px">
      <li><b>Handarbeit</b>Der Frozen Yogurt kommt aus der Maschine, leicht und locker. Alles andere bereiten wir täglich frisch und von Hand vor. Mehrmals am Tag füllen wir neu auf.</li>
      <li><b>Aus der Region</b>Wir wählen unsere Lieferanten sorgfältig aus. Wo es geht, kommen die Zutaten aus der Region. <a class="link" href="frooters-nachhaltigkeit.html">Mehr zur Nachhaltigkeit</a></li>
      <li><b>Überall zu Hause</b>Egal, wo du shoppen gehst: Bei Frooters sollst du dich gleich wohlfühlen. Ein Stück Heimat in der Ferne.</li>
    </ul>
  </section>

  <section class="ws creme" id="picknick">
    <div class="ft">
      <p class="kicker reveal">Der kleine Bruder</p>
      <h2 class="split"><span class="line">Da fehlte</span><span class="line">noch was.</span></h2>
      <p class="gross reveal" style="margin-top:26px">2016 kam Pick Nick dazu: Kaffeespezialitäten, belegte Brötchen und Waffeln.</p>
      <p class="reveal">Ein eigenes Konzept, das Frooters ergänzt. Wir sind gespannt, was die Zukunft noch bringt.</p>
      <a class="btn reveal" href="picknick.html">Zu Pick Nick →</a>
    </div>
  </section>

''' + schluss('Genug gelesen?', 'Probier es<br>selbst.', 'Frooters gibt es in Ochtrup, Osnabrück und Oberhausen.', 'Zu den Standorten', 'frooters.html#orte',
              'Weiterlesen: <a href="frooters-produkte.html">Produkte</a> · <a href="frooters-nachhaltigkeit.html">Nachhaltigkeit</a> · <a href="index.html#jobs">Jobs</a>') + FUSS

# ---------------------------------------------------------------- Nachhaltigkeit
nachhaltig = KOPF.replace('%TITEL%', 'Frooters · Nachhaltigkeit und Ideen für deinen Becher').replace('%BESCHR%', 'Zutaten aus der Region, Mehrweg-Löffel und drei Ideen, was aus einem Frooters-Becher werden kann.') + hero(
    'Nachhaltigkeit', 'Mehrweg ist<br>mein Weg.',
    'Wir gehen sorgsam mit dem um, was die Natur uns gibt. Und wir haben ein paar Ideen, was du mit deinem Becher noch alles machen kannst.',
    'garten.webp', 'Kresse wächst in durchsichtigen Frooters-Bechern',
    '<a class="btn light" href="#ideen">Ideen für deinen Becher ↓</a><a class="btn ghost" href="#loeffel">Mehrweg-Löffel</a>') + wegweiser('frooters-nachhaltigkeit.html') + '''
  <section class="ws" id="natur">
    <div class="ft">
      <p class="kicker reveal">Unsere Haltung</p>
      <h2 class="split"><span class="line">Nachhaltigkeit ist</span><span class="line">in aller Munde.</span></h2>
      <p class="gross reveal" style="margin-top:26px">Auch in deinem? Wir glauben: Wer respektvoll mit Ressourcen umgeht, macht bessere Produkte.</p>
      <p class="reveal">Der Natur verdanken wir die Zutaten für unsere Frozen Yogurts, Säfte und Smoothies. Das verbindet uns mit ihr.</p>
    </div>
    <ul class="wlist reveal" style="margin-top:clamp(26px,3vw,44px);max-width:860px">
      <li><b>Aus der Region</b>Wo immer es geht, beziehen wir unsere Zutaten aus der Region. Kurze Wege schonen die Umwelt und unterstützen die Landwirte vor Ort.</li>
      <li><b>Sorgfältig ausgewählt</b>Wir wählen unsere Lieferanten mit Sorgfalt aus und kennen sie persönlich. Im Becher ist alles ursprünglich und natürlich.</li>
    </ul>
  </section>

  <section class="ws hell" id="loeffel">
    <div class="ft">
      <p class="kicker reveal">Mach mit</p>
      <h2 class="split"><span class="line">Der Löffel</span><span class="line">kommt wieder.</span></h2>
      <p class="gross reveal" style="margin-top:26px">Unsere Löffel sind viel zu schön für den Müll.</p>
      <ol class="fsteps reveal">
        <li><span><b>Mitnehmen</b>Nutze deinen Löffel zu Hause einfach weiter.</span></li>
        <li><span><b>Oder zurückgeben</b>Wirf ihn in die Sammelbox bei uns im Laden. Dann kommt er zurück in unser Mehrwegsystem.</span></li>
      </ol>
      <p class="reveal">Die Umwelt wird es dir danken.</p>
    </div>
  </section>

  <section class="ws" id="ideen">
    <div class="ws-head">
      <p class="kicker reveal">Recyclingideen</p>
      <h2 class="split"><span class="line">Dein Becher</span><span class="line">kann mehr.</span></h2>
      <p class="reveal">Unsere Becher halten lange und lassen sich oft wiederverwenden. Hier sind drei Ideen.</p>
    </div>

    <div class="fduo reveal">
      <div class="ft">
        <h3>1 · Frooters Garten</h3>
        <p>Gib deinem Becher eine neue Aufgabe und dir einen kleinen Garten. Ob Kresse, Blumen oder Tomaten.</p>
        <ul class="ftags"><li>Erde</li><li>Saat: Kresse, Schnittblumen oder Tomatenkerne</li><li>Becher</li></ul>
        <a class="link" href="https://www.youtube.com/watch?v=eaZ0_n2eFWM" target="_blank" rel="noopener">Video ansehen ↗</a>
      </div>
      <ol class="fsteps">
        <li><span>Fülle den Becher zu zwei Dritteln mit Erde.</span></li>
        <li><span>Verteile die Saat gleichmäßig im Becher.</span></li>
        <li><span>Gieße etwas Wasser dazu.</span></li>
        <li><span>Stell den Becher an einen sonnigen Platz.</span></li>
      </ol>
    </div>

    <figure class="fband reveal"><img src="assets/img/frooters/mehr/becher-name.webp" alt="Rote Frooters-Becher mit aufgeklebten Namen" width="1400" height="475" loading="lazy" decoding="async"></figure>
    <div class="fduo reveal" style="margin-top:clamp(26px,3vw,44px)">
      <div class="ft">
        <h3>2 · Dein Name, dein Becher</h3>
        <p>Der Frozen Yogurt ist gegessen, der Smoothie getrunken, aber der Becher lässt dich nicht los? Gut so. Mach ihn zu deinem.</p>
        <ul class="ftags"><li>Buchstaben-Aufkleber</li><li>Frooters-Becher</li></ul>
      </div>
      <ol class="fsteps">
        <li><span>Such dir die Buchstaben für deinen Namen heraus.</span></li>
        <li><span>Klebe sie auf den Becher. Fertig.</span></li>
      </ol>
    </div>

    <figure class="fband reveal"><img src="assets/img/frooters/mehr/adventskalender.webp" alt="Adventskalender aus roten Frooters-Bechern mit Zahlen" width="1920" height="550" loading="lazy" decoding="async"></figure>
    <div class="fduo reveal" style="margin-top:clamp(26px,3vw,44px)">
      <div class="ft">
        <h3>3 · Adventskalender</h3>
        <p>Passend zur Jahreszeit: ein Adventskalender aus Frooters-Bechern. Sieht gut aus und landet nicht im Müll.</p>
        <ul class="ftags"><li>24 Becher</li><li>24 Aufkleber mit den Zahlen 1 bis 24</li><li>24 Servietten</li><li>Geschenkband</li><li>Süßes oder andere Überraschungen</li></ul>
        <a class="link" href="https://www.youtube.com/watch?v=ANCs95oPHYs" target="_blank" rel="noopener">Video ansehen ↗</a>
      </div>
      <ol class="fsteps">
        <li><span>Klebe je eine Zahl auf einen Becher.</span></li>
        <li><span>Stecke abwechselnd rote und grüne Servietten in die Becher.</span></li>
        <li><span>Fülle die Becher mit Süßem oder anderen Überraschungen.</span></li>
        <li><span>Binde die Servietten mit Geschenkband zu und stell den Kalender auf.</span></li>
      </ol>
    </div>
  </section>

''' + schluss('Und jetzt?', 'Hol dir<br>deinen Becher.', 'Frooters gibt es in Ochtrup, Osnabrück und Oberhausen.', 'Zu den Standorten', 'frooters.html#orte',
              'Weiterlesen: <a href="frooters-produkte.html">Produkte</a> · <a href="frooters-geschichte.html">Über Frooters</a>') + FUSS

for name, t in [('frooters-produkte.html', produkte), ('frooters-geschichte.html', geschichte), ('frooters-nachhaltigkeit.html', nachhaltig)]:
    (root / name).write_text(t, encoding='utf-8', newline='\n')
    print(name, 'gebaut')

# Wegweiser auch auf der Frooters-Hauptseite aktuell halten
p = root / 'frooters.html'
t = p.read_text(encoding='utf-8')
import re
neu = re.sub(r'<nav class="fsub".*?</nav>', wegweiser('frooters.html'), t, flags=re.S)
if neu != t:
    p.write_text(neu, encoding='utf-8', newline='\n'); print('frooters.html Wegweiser aktualisiert')
