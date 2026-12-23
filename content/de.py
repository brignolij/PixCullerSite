# -*- coding: utf-8 -*-
# Deutsche Fassung der FAQ und des Blogs der PixCuller-Website. Tokens in Antworten/Artikeln: {pc} {mac} {win} (siehe link_tokens).

BLOG_UI = dict(
    nav="Blog", privacy="Datenschutz", more="Weiterlesen",
    cta_mac="PixCuller für Mac laden", cta_win="PixCuller für Windows laden",
    twin_android="Du nutzt ein Android-Telefon? Lies die Android-Anleitung:",
    twin_iphone="Du nutzt ein iPhone? Lies die iPhone-Anleitung:",
    index={
        "pixculler": dict(
            title="PixCuller Blog – Fotos am Mac oder PC sortieren",
            desc="Tausende Fotos am großen Bildschirm schneller sortieren, ähnliche Aufnahmen vergleichen und iPhone oder Android-Telefon vom Mac oder PC aus aufräumen.",
            h1="Anleitungen zum Sortieren deiner Fotos am Computer",
            intro="Warum ein großer Bildschirm das Sortieren von Fotos so viel schneller macht und wie du damit dein iPhone oder Android-Telefon aufräumst."),
    },
)

FAQ_PIXCULLER = dict(
    title="PixCuller FAQ – Fotos am Mac oder PC sortieren und löschen",
    desc="Tausende Fotos am Computer sortieren, ähnliche Aufnahmen vergleichen, iPhone oder Android-Telefon vom Mac oder PC aus aufräumen: Antworten zu PixCuller.",
    nav_home="PixCuller",
    h1="Fragen und Antworten",
    intro="Wie du deine Fotos am Computer schneller sortierst, dein iPhone oder Android-Telefon von einem Mac oder PC aus aufräumst und was PixCuller mit deinen Fotos macht (und nie macht).",
    qa=[
        ("Woher weiß PixCuller, dass ein Foto schon auf meinem Computer gesichert ist?",
         "Fügen Sie die Ordner, in denen Sie Ihre Fotos ablegen (eine Festplatte, einen USB-Stick), unter „Sicherungsordner“ hinzu. PixCuller sucht dann in ihnen eine identische Kopie jedes Fotos: gleicher Inhalt, nicht nur gleicher Name. Gefundene Fotos bekommen im Raster einen grünen Rahmen, und das Menü bietet zwei Filter, „Gesichert“ und „Nicht gesichert“. Die Ordner werden gemerkt, und die Prüfung ist ab dem zweiten Mal schnell. Wählen Sie die Ordner, in denen Sie Ihre Fotos wirklich sortieren, statt einer ganzen Festplatte: Das geht viel schneller. Ein Live Photo gilt als gesichert, wenn auch sein Video da ist (eine Option überspringt diese Prüfung). Nichts verlässt Ihren Computer."),
        ("Kann ich meine Fotos nach Ort oder Datum suchen?",
         "Ja. Geben Sie einen Ort, ein Land, ein Datum oder einen Dateinamen in das Suchfeld ein: „Mailand“, „Italien“, „August 2026“, „11.02.2025“. Der Ort stammt aus dem GPS der Fotos und wird offline bestimmt, es wird also nichts gesendet. Ein Kalender-Button filtert nach Zeitraum, und das Raster kann einen Abschnitt pro Tag zeigen oder dicht bleiben."),
        ('Wie sortiere ich meine iPhone-Fotos am Computer, Mac oder PC?',
         "Verbinde das iPhone per USB-Kabel mit dem Computer, entsperre es und tippe auf „Vertrauen“, dann öffne <a href=\"{pc}\">PixCuller</a>: Es zeigt deine Fotorolle groß auf dem Bildschirm, gruppiert sie dann nach Reise und stellt ähnliche Aufnahmen nebeneinander, sodass du Hunderte Fotos mit wenigen Klicks markieren kannst. Schritt-für-Schritt-Anleitung: <a href=\"{post:sort-iphone-photos-on-mac-or-pc}\">am Mac oder Windows-PC</a>."),
        ("Warum Fotos am Computer statt auf dem iPhone sortieren?",
         "Ein großer Bildschirm zeigt mehr Fotos auf einmal, mit Maus und Tastatur wählst du Hunderte in Sekunden aus, und Aufnahmen nebeneinander zu vergleichen ist einfacher, als hin und her zu blättern. Eine Fotomediathek mit Tausenden Fotos zu sortieren, kostet am Telefon mehrere Sitzungen und am Mac oder PC deutlich weniger Zeit."),
        ("Was ist PixCuller?",
         "PixCuller ist eine kostenlose Desktop-App für Mac und Windows, die die Fotos deines Telefons oder eines beliebigen Ordners groß auf dem Bildschirm deines Computers zeigt, damit du sie richtig siehst und sortieren kannst. Danach hilft sie bei allem Weiteren: Fotos nach Reisen gruppiert, ähnliche Aufnahmen nebeneinander und gesammeltes Löschen von allem, was nicht behalten werden muss. Sie liest die Fotomediathek eines iPhones oder Android-Telefons per USB-Kabel oder einen beliebigen Fotoordner auf deinem Computer und arbeitet 100 % auf dem Gerät."),
        ("Wie sortiere ich Tausende Fotos schnell?",
         "Öffne die Ansicht „Reisen“: Deine Mediathek ist nach Reisen gruppiert, mit dem Speicherplatz jeder Reise, sodass du mit der größten beginnst. Markiere innerhalb einer Reise Fotos gesammelt, vergleiche die ähnlichen nebeneinander und behalte die beste Aufnahme jeder Gruppe. Filter (eintägige Reisen, ausgeschlossene Orte wie Zuhause oder Arbeit, Größe) grenzen die Auswahl weiter ein."),
        ("Wie gebe ich iPhone Speicher von einem Mac oder PC aus frei?",
         "Verbinde dein iPhone per USB, öffne PixCuller, markiere die Reisen und Fotos, die du nicht mehr brauchst, und bestätige. PixCuller löscht sie direkt über das USB-Kabel, von einem Mac oder unter Windows 10/11 aus, sofern iCloud-Fotos ausgeschaltet ist. Das Löschen ist auf dem iPhone sofort und endgültig; eine Kopie bleibt standardmäßig 30 Tage auf deinem Computer."),
        ("Kann ich Fotos direkt vom Computer aus von meinem iPhone löschen?",
         "Ja. Bei einem iPhone löscht PixCuller die Fotos direkt über das USB-Kabel, von einem Mac oder einem Windows-PC aus, ohne etwas zu kaufen. Zwei Bedingungen: iCloud-Fotos ist auf dem iPhone ausgeschaltet (ist es eingeschaltet, erlaubt Apple dieses Löschen nicht), und du nimmst in Kauf, dass das Löschen auf dem iPhone sofort und endgültig ist: Die Fotos landen nicht in „Zuletzt gelöscht“. Standardmäßig bewahrt PixCuller 30 Tage lang eine Kopie jedes gelöschten Elements auf deinem Computer auf, in einem Ordner „PixCuller Trash“ im Ordner Bilder (ein Kontrollkästchen beim Bestätigen), sodass sich ein Fehler durch erneutes Importieren der Datei rückgängig machen lässt. Live Photos und bearbeitete Fotos werden korrekt behandelt (alle Versionen werden zusammen gelöscht), und PixCuller zeigt bei einem bearbeiteten Foto die bearbeitete Version. Ist iCloud-Fotos eingeschaltet, schalte es aus (Einstellungen > [dein Name] > iCloud > Fotos) oder lösche in der Fotos-App des iPhones."),
        ("Ist das Löschen mit PixCuller endgültig?",
         "Auf einem Telefon ja. Bei einem iPhone oder einem Android-Telefon ist das Löschen über das USB-Kabel auf dem Telefon sofort und endgültig: Die Fotos landen weder in „Zuletzt gelöscht“ noch im Papierkorb des Telefons. Standardmäßig bewahrt PixCuller 30 Tage lang eine Kopie jedes gelöschten Elements auf deinem Computer auf, in einem Ordner „PixCuller Trash“ im Ordner Bilder (ein Kontrollkästchen beim Bestätigen), damit du es erneut importieren kannst. In einem Ordner auf deinem Computer landen die Dateien im Papierkorb."),
        ("Wie verbinde ich mein iPhone mit PixCuller?",
         "Verwende ein USB-Kabel, entsperre das iPhone und tippe auf „Vertrauen“, wenn du dazu aufgefordert wirst. Am Mac ist nichts weiter nötig. Installiere unter Windows die kostenlose App Apple Devices aus dem Microsoft Store, die den Treiber bereitstellt, mit dem PixCuller das iPhone lesen kann."),
        ("Kann ich die Fotos eines Android-Telefons an meinem Mac oder PC sortieren?",
         "Ja, per USB-Kabel: an einem Mac und an jedem Windows-10/11-PC. Du bekommst dieselbe Reiseansicht, denselben Vergleich nebeneinander und dasselbe gesammelte Löschen wie beim iPhone. Auf dem Telefon muss nichts installiert werden."),
        ("Wie verbinde ich mein Android-Telefon?",
         "Schließe das Telefon per USB-Kabel an den Computer an, entsperre es und wähle in seiner USB-Benachrichtigung „Dateiübertragung“. Klicke in PixCuller auf „Android-Telefon“ und dann auf „Per USB verbinden“. Anleitung: <a href=\"{post:sort-android-photos-on-mac-or-pc}\">am Mac oder Windows-PC</a>."),
        ("Warum sieht mein Mac mein Android-Telefon nicht?",
         "Prüfe, ob das Telefon entsperrt ist und in seiner USB-Benachrichtigung „Dateiübertragung“ gewählt ist. Das gilt am Mac wie unter Windows 10/11."),
        ("Muss ich etwas auf meinem Telefon installieren?",
         "Nein. PixCuller funktioniert allein, ohne dass etwas auf dem Telefon installiert werden muss und ohne andere App. Ein iPhone oder ein Android-Telefon braucht nur ein USB-Kabel. Unter Windows braucht das Lesen eines iPhones zusätzlich die kostenlose App Apple Devices auf dem PC, aus dem Microsoft Store."),
        ("Was passiert mit Fotos, die ich auf einem Android-Telefon lösche?",
         "PixCuller löscht sie direkt über das USB-Kabel, nachdem du bestätigt hast. Das Löschen ist sofort und endgültig: Die Fotos landen nicht im Papierkorb des Telefons. Standardmäßig bewahrt PixCuller 30 Tage lang eine Kopie jedes gelöschten Elements auf deinem Computer auf, in einem Ordner „PixCuller Trash“ im Ordner Bilder (ein Kontrollkästchen beim Bestätigen), sodass sich ein Fehler rückgängig machen lässt."),
        ("Wie finde ich doppelte Fotos in einem Ordner auf meinem Mac oder PC?",
         "Öffne den Ordner in PixCuller („Ordner öffnen“ oder per Drag-and-drop ins Fenster ziehen). Die App durchsucht auch die Unterordner, vergleicht, was auf den Fotos zu sehen ist, und versieht exakte Kopien, Serienaufnahmen und fast identische Aufnahmen mit demselben „≈ N“-Abzeichen. Behalte die beste Aufnahme jeder Gruppe und schicke den Rest in den Papierkorb. Anleitung: <a href=\"{post:find-duplicate-photos-on-mac-or-windows}\">am Mac oder unter Windows</a>."),
        ("Kann ich PixCuller für Fotos auf meinem Computer verwenden, nicht auf einem iPhone?",
         "Ja. Öffne einen beliebigen Ordner: PixCuller findet darin ähnliche Fotos, zeigt Markierungen an den ähnlichen und lässt dich vergleichen und löschen."),
        ("Wie findet PixCuller ähnliche Fotos?",
         "Es vergleicht den Inhalt deiner Fotos, nicht ihre Dateinamen, sodass Serienaufnahmen, fast identische Aufnahmen und dieselbe mehrfach aufgenommene Szene in derselben Gruppe landen. Du kannst bis zu 6 Fotos nebeneinander vergleichen und das schärfste, am besten komponierte behalten."),
        ("Wie vergleiche ich ähnliche Fotos nebeneinander?",
         "Wähle eine Gruppe ähnlicher Fotos aus und öffne den Vergleich: Bis zu 6 Fotos werden gleich groß angezeigt, sodass du Schärfe, Gesichtsausdrücke und Bildausschnitt beurteilen kannst. Behalte das beste und markiere den Rest."),
        ("Funktioniert PixCuller unter Windows?",
         "Ja: Windows 10 und 11 (64 Bit). Zum Lesen eines iPhones ist die kostenlose App Apple Devices aus dem Microsoft Store nötig. Die App ist noch nicht codesigniert, daher zeigt Windows SmartScreen beim ersten Start eventuell eine Warnung: Wähle „Weitere Informationen“ und dann „Trotzdem ausführen“."),
        ("Welche Macs unterstützt PixCuller?",
         "Macs mit Apple Silicon. Die App ist von Apple signiert und notarisiert, sodass sie ohne Sicherheitswarnung geöffnet wird."),
        ("Ist PixCuller kostenlos? Gibt es ein Abo?",
         "Ja, PixCuller ist kostenlos, ohne Abo und ohne In-App-Kauf. Durchsehen, Vergleichen, Sortieren und Löschen sind kostenlos, auf einem Telefon wie in einem Ordner auf deinem Computer."),
        ("Sendet PixCuller meine Fotos an einen Server oder in die Cloud?",
         "Nein. PixCuller arbeitet 100 % auf dem Gerät: kein Konto, keine Cloud, und kein Foto, kein Video und kein Standort wird jemals irgendwohin gesendet. Die Ortserkennung und die Erkennung ähnlicher Fotos laufen auf deinem Computer. Es können nur anonyme, abschaltbare Nutzungsstatistiken gesendet werden."),
        ("Verändert PixCuller meine Originalfotos?",
         "Nein. PixCuller liest deine Fotos nur, um sie anzuzeigen und zu vergleichen. Die einzige Änderung, die es je vornimmt, ist das Löschen, das du bestätigst."),
        ("Wie blende ich mein Zuhause und meinen Arbeitsplatz in der Reiseansicht aus?",
         "Füge sie als ausgeschlossene Orte hinzu: Der Alltag erscheint dann nicht mehr als Reise und deine echten Reisen treten hervor."),
        ("Kann ich nach einem Urlaub am Computer aufräumen?",
         "Ja, das ist der typische Einsatz. Verbinde nach einer Reise das Telefon, öffne diese Reise in PixCuller, vergleiche die ähnlichen Aufnahmen, behalte die beste jeder Gruppe und lösche den Rest."),
        ("Kann ich PixCuller nutzen, um ein Fotoalbum oder ein Backup vorzubereiten?",
         "PixCuller hilft dir zu entscheiden, was behaltenswert ist: Sortiere die Reise, entferne die doppelten und fast identischen Aufnahmen und sichere oder teile dann, was übrig bleibt."),
    ],
    footer_copy="© 2026 PixCuller. Entwickelt von Jeffrey Brignoli.",
    footer_privacy="Datenschutz", footer_kofi="Ko-fi",
)

BLOG = {
"pixculler": [
dict(slug="sort-iphone-photos-on-mac-or-pc",
     title="iPhone-Fotos am Mac oder PC sortieren, löschen und Speicherplatz freigeben",
     desc="iPhone-Fotos am Mac oder Windows-PC sortieren, ähnliche Aufnahmen vergleichen und per USB löschen, um Speicherplatz auf dem iPhone freizugeben.",
     h1="So sortierst du deine iPhone-Fotos am Mac oder PC, löschst sie und gibst Speicherplatz frei",
     body="""      <p class="answer">Ja: Mit PixCuller sortierst du deine iPhone-Fotos per USB-Kabel an einem Mac oder Windows-PC und löschst sie direkt vom iPhone, sofern iCloud-Fotos ausgeschaltet ist. Das Löschen ist auf dem iPhone endgültig, aber PixCuller bewahrt standardmäßig 30 Tage lang eine Kopie auf deinem Computer auf.</p>

      <p>Eine volle Fotorolle auf dem iPhone zu sortieren heißt stundenlang tippen. Am Computer siehst du viel mehr Fotos auf einmal, wählst mit der Maus aus und vergleichst Aufnahmen auf einem großen Bildschirm. So geht es, mit den Bordmitteln und mit einer eigenen App.</p>

      <h2>Mit den Bordmitteln deines Computers</h2>
      <ul>
        <li><strong>Mac, Fotos:</strong> importiert eine Kopie deiner iPhone-Fotos auf den Mac. Nützlich als Backup, aber es sagt dir nicht, was du auf dem iPhone löschen kannst.</li>
        <li><strong>Mac, Digitale Bilder:</strong> listet die Fotos des iPhone als einfache Dateien auf, ohne Gruppierung nach Reise und ohne Vergleich ähnlicher Aufnahmen.</li>
        <li><strong>Windows, Fotos-App:</strong> importiert eine Kopie auf den PC. Gut als Backup, aber sie hilft dir nicht bei der Entscheidung, was weg kann.</li>
        <li><strong>Windows, Datei-Explorer:</strong> zeigt die Fotos des iPhone in Ordnern wie 100APPLE, benannt IMG_0001 und so weiter, ohne Reisen und ohne Vergleich ähnlicher Aufnahmen.</li>
      </ul>
      <p>Das funktioniert, aber bei Tausenden Fotos scrollst du trotzdem durch eine einzige lange Liste.</p>

      <h2>Am Mac: PixCuller installieren und iPhone anschließen</h2>
      <p><strong>1. PixCuller installieren.</strong> <a href="{mac}">Kostenlos herunterladen</a>: für Apple Silicon, von Apple signiert und notarisiert.</p>
      <p><strong>2. iPhone anschließen.</strong> Verbinde es per USB-Kabel, entsperre es und tippe auf „Vertrauen“. Am Mac ist nichts weiter nötig.</p>

      <h2>Unter Windows: PixCuller installieren und iPhone anschließen</h2>
      <p><strong>1. Apple Devices installieren.</strong> Installiere die kostenlose App Apple Devices aus dem Microsoft Store: Windows braucht sie, um ein iPhone zu lesen.</p>
      <p><strong>2. PixCuller installieren.</strong> Aus dem Microsoft Store oder <a href="{win}">kostenlos herunterladen</a> (Windows 10/11, 64 Bit; <a href="{win_arm}">ARM64</a>). Der Download ist noch nicht signiert, daher kann SmartScreen beim ersten Start warnen.</p>
      <p><strong>3. iPhone anschließen.</strong> Verbinde es per USB-Kabel, entsperre es und tippe auf „Vertrauen“.</p>

      <h2>Sortieren, vergleichen und löschen (Mac und Windows)</h2>
      <p><strong>1. Reise für Reise sortieren.</strong> Die Ansicht „Reisen“ gruppiert deine Fotorolle nach Datum und Ort und zeigt, wie viel Platz jede Reise belegt. Fang mit der größten an.</p>
      {shot:trips|Die Ansicht „Reisen“ in PixCuller: Die Fotorolle des iPhones ist nach Reisen gruppiert, jede Reise zeigt ihren Speicherplatz.}
      <p><strong>2. Vergleichen und markieren.</strong> Ähnliche Fotos tragen ein Abzeichen: Öffne bis zu sechs nebeneinander, behalte das beste und markiere den Rest, dazu Bildschirmfotos und große Videos, die du nicht brauchst.</p>
      {shot:compare|Der Vergleich in PixCuller: Sechs ähnliche Fotos stehen gleich groß nebeneinander, das beste ist ausgewählt und der Rest zum Löschen markiert.}
      <p><strong>3. Sicher löschen.</strong> Bei ausgeschaltetem iCloud-Fotos löscht PixCuller die Fotos direkt über das USB-Kabel. Das Löschen ist auf dem iPhone sofort und endgültig: Die Fotos landen nicht in „Zuletzt gelöscht“. Standardmäßig bewahrt PixCuller 30 Tage lang eine Kopie jedes gelöschten Elements auf deinem Computer auf, in einem Ordner „PixCuller Trash“ im Ordner Bilder, sodass sich ein Fehler durch erneutes Importieren der Datei rückgängig machen lässt. Ist iCloud-Fotos eingeschaltet, schalte es aus (Einstellungen > [dein Name] > iCloud > Fotos) oder lösche in der Fotos-App des iPhones.</p>

      <h2>Gut zu wissen</h2>
      <ul>
        <li>Alles bleibt auf deinem Computer und deinem iPhone: kein Konto, keine Cloud, kein Upload.</li>
        <li>PixCuller verändert nie deine Originale und löscht nur, was du bestätigst.</li>
        <li>PixCuller ist kostenlos, und das Sortieren eines Fotoordners, der schon auf dem Computer liegt, ist nie begrenzt.</li>
      </ul>"""),
dict(slug="find-duplicate-photos-on-mac-or-windows",
     title="Doppelte Fotos am Mac oder PC finden, sortieren und löschen",
     desc="Doppelte und ähnliche Fotos am Mac oder unter Windows finden, sortieren und löschen: Kopien, Serien und fast identische Aufnahmen, Speicherplatz freigeben.",
     h1="So findest du doppelte und ähnliche Fotos am Mac oder unter Windows, sortierst sie und löschst den Rest",
     body="""      <p class="answer">Öffne den Ordner in PixCuller, und die App findet exakte Kopien, Serienaufnahmen und fast identische Aufnahmen, am Mac wie unter Windows, auch auf externen Festplatten. Markierte Dateien landen im Papierkorb, sodass du sie wiederherstellen kannst und Speicherplatz erst freigibst, wenn du bestätigst.</p>

      <p>Jahre voller Importe, Speicherkarten und Backups verteilen dieselben Fotos auf viele Ordner deines Computers. Manche sind exakte Kopien, die meisten sind fast identische Aufnahmen desselben Moments. So findest du beides, behältst die beste Aufnahme und gibst Speicherplatz frei.</p>

      <h2>Was Mac und Windows bieten</h2>
      <ul>
        <li><strong>Mac, Finder:</strong> Ein Ordner nach Name oder Größe sortiert verrät offensichtliche Kopien wie „IMG_1234 Kopie.jpg“, aber keine zwei verschiedenen Aufnahmen derselben Szene.</li>
        <li><strong>Mac, Fotos:</strong> Das Album „Duplikate“ deckt nur Fotos ab, die schon in der Fotos-Mediathek liegen, nicht deine anderen Ordner oder Festplatten.</li>
        <li><strong>Windows, Datei-Explorer:</strong> Sortieren nach Name, Größe oder Datum hilft bei offensichtlichen Kopien, erkennt aber nicht, dass zwei verschiedene Dateien dieselbe Szene zeigen.</li>
        <li><strong>Windows, Fotos-App:</strong> gut zum Ansehen und Importieren, aber ohne Werkzeug, um ähnliche Aufnahmen zu finden und die beste auszuwählen.</li>
      </ul>

      <h2>Am Mac: PixCuller installieren</h2>
      <p><a href="{mac}">Kostenlos herunterladen</a>: für Apple Silicon, von Apple signiert und notarisiert.</p>

      <h2>Unter Windows: PixCuller installieren</h2>
      <p>Kostenlos <a href="{win}">für Windows 10 oder 11</a> (64 Bit; <a href="{win_arm}">ARM64</a>) herunterladen oder aus dem Microsoft Store holen. Der Download ist noch nicht signiert, daher kann SmartScreen beim ersten Start warnen.</p>

      <h2>Duplikate finden, sortieren und löschen (Mac und Windows)</h2>
      <p><strong>1. Ordner öffnen.</strong> Klicke auf „Ordner öffnen“ oder ziehe einen Ordner ins Fenster. Unterordner sind eingeschlossen, ebenso externe Festplatten.</p>
      {shot:grid|Ein geöffneter Fotoordner in PixCuller: Exakte Kopien und fast identische Aufnahmen tragen dasselbe „≈ N“-Abzeichen im Raster.}
      <p><strong>2. Auf die Abzeichen achten.</strong> PixCuller vergleicht den Inhalt der Fotos, nicht ihre Namen: Exakte Kopien, Serienaufnahmen und fast identische Aufnahmen tragen dasselbe „≈ N“-Abzeichen.</p>
      <p><strong>3. Die beste Aufnahme behalten.</strong> Öffne eine Gruppe, vergleiche bis zu sechs Fotos nebeneinander, behalte das schärfste und markiere den Rest.</p>
      {shot:compare|Eine Gruppe ähnlicher Fotos in PixCuller: Bis zu sechs Aufnahmen stehen nebeneinander, das schärfste bleibt, der Rest ist markiert.}
      <p><strong>4. Sicher löschen.</strong> Markierte Dateien landen im Papierkorb, wo du sie wiederherstellen kannst, falls du es dir anders überlegst (am Mac mit „Zurücklegen“).</p>

      <h2>Welches Foto einer Gruppe behalten?</h2>
      <p>Wenn fast identische Aufnahmen nebeneinanderstehen, beurteile sie in dieser Reihenfolge:</p>
      <ol>
        <li><strong>Schärfe.</strong> Zoome auf die Augen oder das Hauptmotiv. Ein unscharfes Motiv scheidet aus.</li>
        <li><strong>Ausdruck.</strong> Offene Augen, natürliches Lächeln, niemand blinzelt.</li>
        <li><strong>Bildausschnitt.</strong> Nichts abgeschnitten, ein ruhiger Hintergrund, ein gerader Horizont.</li>
        <li><strong>Moment.</strong> Sind zwei Aufnahmen gleich gut, behalte die lebendigere. Im Zweifel behalte zwei.</li>
      </ol>

      <h2>Gut zu wissen</h2>
      <ul>
        <li>Unterstützt werden JPEG, HEIC, PNG, TIFF, WebP und RAW-Dateien (CR2, CR3, NEF, ARW, RAF, ORF, RW2, DNG) sowie MOV- und MP4-Videos. Für HEIC-Vorschaubilder braucht Windows die kostenlosen HEIF-Bilderweiterungen von Microsoft.</li>
        <li>Fotos werden nach ihren EXIF-Daten datiert, kopierte Ordner sortieren sich also weiterhin nach dem Tag der Aufnahme.</li>
        <li>Das Sortieren eines Ordners ist kostenlos und nie begrenzt. Alles läuft auf deinem Computer: kein Konto, kein Upload.</li>
        <li>Am Mac werden Fotos-Mediatheken und App-Pakete im Ordner übersprungen, PixCuller wühlt also nie in den Dateien einer anderen App.</li>
      </ul>"""),
dict(slug="sort-photo-folder-external-drive",
     title="Großen Fotoordner oder externe Festplatte sortieren und Doppelte löschen",
     desc="Alte Backups, Speicherkarten, eine externe Festplatte voller Fotos: Tausende Dateien nach Reisen sortieren, Doppelte löschen und Speicherplatz freigeben.",
     h1="So sortierst du einen großen Fotoordner oder eine externe Festplatte und löschst, was überflüssig ist",
     body="""      <p class="answer">Öffne den obersten Ordner in PixCuller: Die App durchsucht alle Unterordner, gruppiert die Fotos nach Reisen und markiert fast identische Aufnahmen, sodass du Tausende Dateien in einer Sitzung sortierst. Gelöscht wird erst, wenn du bestätigst, und die Dateien landen im Papierkorb, wo ein Fehler rückgängig zu machen ist.</p>

      <p>Jeder hat so einen: einen Ordner „Fotos sortieren“, ein altes Handy-Backup, eine externe Festplatte, die über zehn Jahre voll geworden ist. Tausende Dateien, keine Ordnung, viele fast identische Aufnahmen. Hier eine Methode, die du in einer Sitzung schaffst.</p>

      <h2>1. Den ganzen Ordner auf einmal öffnen</h2>
      <p>Geh nicht Ordner für Ordner vor. Öffne den obersten Ordner in <a href="{pc}">PixCuller</a> („Ordner öffnen“ oder ins Fenster ziehen): Unterordner sind eingeschlossen, und jedes Foto wird nach seinen EXIF-Daten datiert, nicht nach dem Tag, an dem es kopiert wurde.</p>
      {shot:grid|Ein großer Fotoordner in PixCuller: Alle Fotos der Unterordner erscheinen in einem Raster, nach Aufnahmedatum geordnet.}

      <h2>2. Die Reisen sichtbar machen</h2>
      <p>Die Ansicht „Reisen“ gruppiert Fotos nach Datum und Ort und zeigt den Speicherplatz jeder Gruppe. Zehn Jahre Dateien werden zu einer Liste von Reisen und Ereignissen, und du beginnst mit der größten.</p>
      {shot:trips|Die Ansicht „Reisen“ in PixCuller: Zehn Jahre Dateien einer Festplatte sind nach Reisen und Ereignissen gruppiert, mit dem Speicherplatz jeder Gruppe.}

      <h2>3. Die Beinahe-Kopien zusammenfassen</h2>
      <p>Serienaufnahmen, wiederholte Versuche und Kopien derselben Aufnahme tragen ein „≈ N“-Abzeichen. Vergleiche bis zu sechs nebeneinander, behalte die beste und markiere den Rest. Allein dieser Schritt entfernt oft einen großen Teil der Dateien.</p>

      <h2>4. Das Offensichtliche markieren</h2>
      <p>Bildschirmfotos, verwackelte Aufnahmen, versehentliche Videos: Markiere sie nebenbei. Gelöscht wird erst, wenn du bestätigst.</p>

      <h2>5. Sicher löschen</h2>
      <p>Bestätigte Dateien landen im Papierkorb (am Mac wie unter Windows), ein Fehler lässt sich also rückgängig machen. Leere ihn erst, wenn du sicher bist.</p>

      <h2>Warum ein Computer schneller ist als ein Telefon</h2>
      <ul>
        <li><strong>Mehr auf dem Bildschirm:</strong> Dutzende Fotos auf einmal statt einer Handvoll.</li>
        <li><strong>Präzise Auswahl:</strong> Mit Maus und Tastatur wählst du Hunderte Fotos in Sekunden aus.</li>
        <li><strong>Echter Vergleich:</strong> ähnliche Fotos nebeneinander, so groß, dass Schärfe und Ausdruck zu erkennen sind.</li>
      </ul>

      <h2>Tipps für eine lange Sitzung</h2>
      <ul>
        <li>Arbeite Reise für Reise, statt durch die ganze Mediathek zu scrollen, und lösche am Ende jeder Reise, damit du den Fortschritt siehst.</li>
        <li>Blende Orte aus, die dich nicht interessieren (Zuhause, Arbeit), damit die echten Reisen auffallen, und filtere nach Größe, um große Dateien zu finden.</li>
        <li>Entscheide schnell: Sehen zwei Aufnahmen gleich aus, behalte eine.</li>
      </ul>

      <h2>Gut zu wissen</h2>
      <ul>
        <li>RAW-Dateien von Kameras (CR2, CR3, NEF, ARW, RAF, ORF, RW2, DNG) werden neben JPEG, HEIC, PNG und Videos unterstützt.</li>
        <li>Das Sortieren von Ordnern ist kostenlos und nie begrenzt, am Mac (<a href="{mac}">Download</a>) und unter Windows (<a href="{win}">Download</a>).</li>
        <li>Deine Originale werden nie verändert: Die einzige Änderung von PixCuller ist das Löschen, das du bestätigst.</li>
      </ul>"""),
dict(slug="sort-android-photos-on-mac-or-pc",
     title="Android-Fotos am Mac oder PC sortieren, löschen und Speicherplatz freigeben",
     desc="Android-Fotos am Mac oder Windows-PC per USB sortieren, ähnliche Aufnahmen vergleichen und löschen, um Speicherplatz auf dem Telefon freizugeben.",
     h1="So sortierst du deine Android-Fotos am Mac oder PC, löschst sie und gibst Speicherplatz frei",
     body="""      <p class="answer">Ja: Mit PixCuller sortierst du die Fotos deines Android-Telefons per USB-Kabel an einem Mac oder Windows-PC und löschst, was du nicht brauchst; auf dem Telefon muss nichts installiert werden. Das Löschen ist auf dem Telefon sofort und endgültig, aber PixCuller bewahrt standardmäßig 30 Tage lang eine Kopie auf deinem Computer auf.</p>

      <p>Ein Computer ist der beste Ort, um eine große Fotorolle zu sortieren, mit großem Bildschirm, Maus und Vergleich nebeneinander. Die Bordmittel lesen ein Android-Telefon aber meist nur als lange Liste von Dateinamen, und am Mac passiert beim Anschließen oft gar nichts Nützliches. Hier steht, was sie können, und ein schnellerer Weg.</p>

      <h2>Mit den Bordmitteln deines Computers</h2>
      <ul>
        <li><strong>Mac, Digitale Bilder:</strong> sieht das Telefon eventuell, wenn du in der USB-Benachrichtigung „Fotos übertragen“ (PTP) wählst, aber nur als flache Dateiliste, ohne Gruppierung und ohne Vergleich ähnlicher Aufnahmen.</li>
        <li><strong>Mac, Android File Transfer von Google:</strong> wird nicht mehr gepflegt und kopiert ohnehin nur Dateien.</li>
        <li><strong>Windows, Datei-Explorer:</strong> Nachdem du am Telefon „Dateiübertragung“ gewählt hast, erscheint der Ordner DCIM als Dateien. Du kannst dort löschen, aber ohne Gruppierung und ohne Vergleich ähnlicher Aufnahmen.</li>
        <li><strong>Windows, Fotos-App:</strong> importiert eine Kopie auf den PC. Gut als Backup, aber sie sagt dir nicht, was du vom Telefon entfernen kannst.</li>
        <li><strong>Windows, Smartphone-Link:</strong> zeigt nur die letzten Fotos, eines nach dem anderen.</li>
        <li><strong>Cloud-Upload:</strong> alles an einen Online-Dienst zu senden, nur um es zu sortieren, ist langsam, verbraucht dein Datenvolumen und legt deine Fotos auf dem Server eines anderen ab.</li>
      </ul>

      <h2>Am Mac: PixCuller installieren</h2>
      <p><a href="{mac}">PixCuller für Mac kostenlos herunterladen</a> (Apple Silicon). Auf dem Telefon muss nichts installiert werden.</p>

      <h2>Unter Windows: PixCuller installieren</h2>
      <p>Hole es dir kostenlos <a href="{win}">für Windows 10 oder 11</a> (64 Bit; <a href="{win_arm}">ARM64</a>) oder aus dem Microsoft Store. Der Download ist noch nicht signiert, daher kann SmartScreen beim ersten Start warnen. Auf dem Telefon muss nichts installiert werden.</p>

      <h2>Verbinden, sortieren und löschen (Mac und Windows)</h2>
      <p><strong>1. Per USB verbinden.</strong> Schließe das Telefon per USB-Kabel an, entsperre es und wähle in seiner USB-Benachrichtigung „Dateiübertragung“. Klicke dann in PixCuller auf „Android-Telefon“ und auf „Per USB verbinden“.</p>
      {shot:android|Der Android-Bildschirm in PixCuller: Das per USB verbundene Telefon ist ausgewählt und seine Fotorolle wird geladen.}
      <p><strong>2. Reise für Reise sortieren.</strong> Die Ansicht „Reisen“ gruppiert die Fotorolle nach Datum und Ort und zeigt, wie viel Platz jede Reise belegt. Fang mit der größten an.</p>
      <p><strong>3. Vergleichen und markieren.</strong> Ähnliche Fotos tragen ein Abzeichen: Vergleiche bis zu sechs nebeneinander, behalte das beste und markiere den Rest, dazu Screenshots und große Videos.</p>
      {shot:compare|Der Vergleich in PixCuller: Sechs ähnliche Fotos des Android-Telefons stehen gleich groß nebeneinander, das beste bleibt und der Rest ist markiert.}
      <p><strong>4. Sicher löschen.</strong> Klicke auf „Löschen“ und bestätige. PixCuller löscht die Fotos direkt über das Kabel: Das Löschen ist auf dem Telefon sofort und endgültig (die Fotos landen nicht in seinem Papierkorb), aber standardmäßig bewahrt PixCuller 30 Tage lang eine Kopie jedes gelöschten Elements auf deinem Computer auf, in einem Ordner „PixCuller Trash“ im Ordner Bilder, sodass sich ein Fehler rückgängig machen lässt.</p>

      <h2>Brauche ich Google One?</h2>
      <p>Cloud-Speicher ist eine gute Sicherung, bewahrt aber alles auf, auch Duplikate. Wenn du zuerst aufräumst, brauchst du weniger Speicherplatz, auf dem Telefon und in der Cloud.</p>

      <h2>Gut zu wissen</h2>
      <ul>
        <li>Alles bleibt auf deinem Computer und deinem Telefon: kein Konto, keine Cloud, kein Upload.</li>
        <li>PixCuller verändert nie deine Originale und löscht nur, was du bestätigst.</li>
        <li>Das Löschen im Datei-Explorer unter Windows ist endgültig, ohne Kopie; PixCuller bewahrt standardmäßig die 30-Tage-Kopie auf deinem Computer auf.</li>
        <li>PixCuller ist kostenlos, ohne Abo, und das Sortieren eines Ordners auf dem Computer funktioniert genauso.</li>
        <li>Du hast auch ein iPhone? Es wird ebenfalls per USB-Kabel mit dem Computer verbunden.</li>
      </ul>"""),
],
}
