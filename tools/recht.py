"""Baut impressum.html und datenschutz.html (Stand 15.12.2026).
Firmenangaben aus dem bisherigen Impressum auf frooters.de, Gesetzesstellen aktualisiert (§ 5 DDG statt § 5 TMG; OS-Plattform der EU seit 20.07.2025 abgeschaltet).
Aufruf: python tools/recht.py   (danach python tools/stand.py)"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent

FUSS_TEXT = '<p>© 2026 Genussmanufaktur GmbH &amp; Co. KG · Dachsweg 19, 48607 Ochtrup · <a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a></p>'

def seite(datei, titel, beschr, h1, inhalt):
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101114">
<title>{titel} · Genussmanufaktur</title>
<meta name="description" content="{beschr}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/hanken.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/base.css">
<link rel="stylesheet" href="css/recht.css">
</head>
<body>
<header class="rbar">
  <a class="rback" href="index.html"><i>←</i> Genussmanufaktur</a>
  <nav aria-label="Genusswelten"><a href="frooters.html">Frooters</a><a href="picknick.html">Pick Nick</a><a href="bowlers.html">Bowlers</a><a href="nyd.html">Café nyd</a></nav>
</header>
<main class="recht">
  <h1>{h1}</h1>
{inhalt}
</main>
<footer class="foot">
  {FUSS_TEXT}
</footer>
</body>
</html>
'''

IMPRESSUM = '''  <section>
    <h2>Angaben gemäß § 5 DDG</h2>
    <p>Genussmanufaktur GmbH &amp; Co. KG<br>Dachsweg 19<br>48607 Ochtrup</p>
  </section>
  <section>
    <h2>Kontakt</h2>
    <p>Telefon: <a href="tel:+49255379205">02553 79205</a><br>Telefax: 02553 79499<br>E-Mail: <a href="mailto:info@frooters.eu">info@frooters.eu</a></p>
  </section>
  <section>
    <h2>Register und Steuer</h2>
    <p>Sitz: Ochtrup<br>Registergericht: Amtsgericht Steinfurt, HRA 6132<br>Umsatzsteuer-Identifikationsnummer gemäß § 27a UStG: DE815266320</p>
  </section>
  <section>
    <h2>Persönlich haftende Gesellschafterin</h2>
    <p>Genussmanufaktur Verwaltungs GmbH<br>Sitz: Ochtrup<br>Registergericht: Amtsgericht Steinfurt, HRB 9209<br>Geschäftsführer: Christian Kötterheinrich</p>
  </section>
  <section>
    <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
    <p>Christian Kötterheinrich, Dachsweg 19, 48607 Ochtrup</p>
  </section>
  <section>
    <h2>Verbraucherstreitbeilegung</h2>
    <p>Die Genussmanufaktur GmbH &amp; Co. KG nimmt nicht an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teil.</p>
  </section>
  <section>
    <h2>Website</h2>
    <p>Gestaltung und Umsetzung: Leon Oßendorf, <a href="https://leonossendorf.de/gastro/" target="_blank" rel="noopener">leonossendorf.de</a></p>
  </section>
  <section>
    <h2>Bildnachweise</h2>
    <ul>
      <li>Fotos und Logos: Genussmanufaktur GmbH &amp; Co. KG (Frooters, Pick Nick, Bowlers, Café nyd)</li>
      <li>Produktfotografie Frooters: Schmees Ladenbau GmbH</li>
      <li>Karte der Standorte: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>-Mitwirkende, Lizenz ODbL</li>
      <li>Regenwald-Rundumbild und Holzmaserung: <a href="https://polyhaven.com/" target="_blank" rel="noopener">Poly Haven</a>, CC0</li>
      <li>Ube-Knolle: Obsidian Soul, <a href="https://commons.wikimedia.org/wiki/File:Dioscorea_alata_-_Purple_yam_tuber_-_Mindanao,_Philippines.jpg" target="_blank" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a></li>
      <li>Ube-Eis: Alexander Grey, Unsplash</li>
    </ul>
  </section>
'''

DATENSCHUTZ = '''  <p class="stand">Stand: Dezember 2026</p>
  <section>
    <h2>Das Wichtigste vorab</h2>
    <p>Auf dieser Website gibt es keine Cookies, kein Tracking und keine Besucherstatistik. Es werden keine Inhalte von anderen Anbietern eingebunden, auch die Schriften liegen auf unserem eigenen Webspace. Personenbezogene Daten fallen nur an, wenn du die Seite aufrufst (technisch nötig, siehe Hosting) oder wenn du uns über das Formular oder per E-Mail schreibst.</p>
  </section>
  <section>
    <h2>Verantwortlich</h2>
    <p>Genussmanufaktur GmbH &amp; Co. KG<br>Dachsweg 19, 48607 Ochtrup<br>Telefon: <a href="tel:+49255379205">02553 79205</a><br>E-Mail: <a href="mailto:info@frooters.eu">info@frooters.eu</a></p>
    <p>Vertreten durch die Genussmanufaktur Verwaltungs GmbH, diese vertreten durch den Geschäftsführer Christian Kötterheinrich.</p>
  </section>
  <section>
    <h2>Hosting und Aufruf der Website</h2>
    <p>Die Website liegt bei GitHub Pages, einem Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Wenn du eine Seite aufrufst, verarbeitet GitHub technisch notwendige Daten: deine IP-Adresse, Datum und Uhrzeit, die aufgerufene Adresse und Angaben zu Browser und Betriebssystem. Das ist nötig, um die Seite auszuliefern, sie stabil zu halten und Angriffe abzuwehren.</p>
    <p>Rechtsgrundlage ist unser berechtigtes Interesse an einer sicheren und funktionierenden Website (Art. 6 Abs. 1 lit. f DSGVO). Wir selbst erhalten diese Daten nicht und werten sie nicht aus. GitHub ist nach dem EU-US Data Privacy Framework zertifiziert. Für Übermittlungen an so zertifizierte Unternehmen gilt der Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO). Mehr dazu in der <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
    <p>Die Verbindung zur Website ist verschlüsselt (HTTPS).</p>
  </section>
  <section>
    <h2>Kontaktformular und E-Mail</h2>
    <p>Wenn du uns über das Kontaktformular schreibst, verarbeiten wir das gewählte Thema, deinen Namen, deine E-Mail-Adresse, deine Nachricht und bei Bewerbungen die Stelle und deine Unterlagen. Die Angaben werden verschlüsselt übertragen und als E-Mail an info@frooters.eu zugestellt, Bewerbungen an bewerbungen@frooters.eu. Auf der Website selbst wird nichts gespeichert.</p>
    <p>Für die Übermittlung setzen wir als Auftragsverarbeiter (Art. 28 DSGVO) Cloudflare Workers (Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, USA) und Resend (Resend, Inc., 2261 Market Street #5039, San Francisco, CA 94114, USA) ein. Dabei können Daten in die USA übertragen werden. Beide Anbieter sind unter dem EU-US Data Privacy Framework zertifiziert (Art. 45 DSGVO). Zum Schutz vor Missbrauch des Formulars wird deine IP-Adresse kurz verarbeitet, aber nicht dauerhaft gespeichert.</p>
    <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn es um einen Vertrag oder eine Anfrage dazu geht, sonst unser berechtigtes Interesse, Anfragen zu beantworten (Art. 6 Abs. 1 lit. f DSGVO). Gleiches gilt, wenn du uns direkt per E-Mail schreibst.</p>
    <p>Unsere Postfächer liegen bei der IONOS SE, Elgendorfer Straße 57, 56410 Montabaur. IONOS verarbeitet die E-Mails in unserem Auftrag (Art. 28 DSGVO). Wir löschen deine Nachricht, wenn dein Anliegen erledigt ist, außer gesetzliche Aufbewahrungspflichten verlangen eine längere Speicherung (zum Beispiel für Geschäftsbriefe nach § 257 HGB und § 147 AO).</p>
  </section>
  <section>
    <h2>Bewerbungen</h2>
    <p>Bewerbungen schickst du über das Kontaktformular oder per E-Mail an <a href="mailto:bewerbungen@frooters.eu">bewerbungen@frooters.eu</a>. Wir verarbeiten deine Angaben und Unterlagen nur für das Bewerbungsverfahren. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO in Verbindung mit § 26 BDSG. Zugriff haben nur die Personen, die über die Bewerbung entscheiden.</p>
    <p>Kommt keine Anstellung zustande, löschen wir deine Unterlagen spätestens sechs Monate nach Abschluss des Verfahrens. So lange brauchen wir sie, um uns gegen mögliche Ansprüche nach dem Allgemeinen Gleichbehandlungsgesetz verteidigen zu können. Wirst du eingestellt, kommen die Unterlagen in die Personalakte.</p>
  </section>
  <section>
    <h2>Links zu anderen Angeboten</h2>
    <p>Wir verlinken zum Beispiel auf Google Maps für den Weg, auf Instagram, YouTube und die Seiten der Einkaufscenter. Diese Inhalte sind nicht eingebunden. Erst wenn du einen solchen Link anklickst, verlässt du unsere Seite. Ab dann gelten die Datenschutzregeln des jeweiligen Anbieters.</p>
  </section>
  <section>
    <h2>Deine Rechte</h2>
    <p>Du hast das Recht auf Auskunft über deine gespeicherten Daten (Art. 15 DSGVO), auf Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18) und Datenübertragbarkeit (Art. 20). Verarbeiten wir Daten auf Grundlage unseres berechtigten Interesses, kannst du dem jederzeit widersprechen (Art. 21 DSGVO). Eine kurze E-Mail an <a href="mailto:info@frooters.eu">info@frooters.eu</a> genügt.</p>
    <p>Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO). Für uns zuständig ist die Landesbeauftragte für Datenschutz und Informationsfreiheit Nordrhein-Westfalen, Kavalleriestraße 2–4, 40213 Düsseldorf, <a href="https://www.ldi.nrw.de/" target="_blank" rel="noopener">www.ldi.nrw.de</a>.</p>
    <p>Du bist nicht verpflichtet, uns Daten zu geben. Ohne deine Angaben können wir dir aber nicht antworten. Eine automatisierte Entscheidungsfindung nach Art. 22 DSGVO findet nicht statt.</p>
  </section>
'''

(root / 'impressum.html').write_text(seite('impressum.html', 'Impressum', 'Impressum der Genussmanufaktur GmbH & Co. KG aus Ochtrup, Dachmarke von Frooters, Pick Nick, Bowlers und Café nyd.', 'Impressum', IMPRESSUM), encoding='utf-8', newline='\n')
(root / 'datenschutz.html').write_text(seite('datenschutz.html', 'Datenschutz', 'Datenschutzerklärung der Genussmanufaktur GmbH & Co. KG: keine Cookies, kein Tracking, Hosting, Kontakt und Bewerbungen.', 'Datenschutz', DATENSCHUTZ), encoding='utf-8', newline='\n')
print('impressum.html und datenschutz.html gebaut')
