# -*- coding: utf-8 -*-
# Italian translation of the FAQ and blog of the PixCuller site (source: en.py). Tokens in answers/articles: {pc} {mac} {win} (see link_tokens).

BLOG_UI = dict(
    nav="Blog", privacy="Privacy", more="Continua a leggere",
    cta_mac="Scarica PixCuller per Mac", cta_win="Scarica PixCuller per Windows",
    twin_android="Usi un telefono Android? Leggi la guida per Android:",
    twin_iphone="Usi un iPhone? Leggi la guida per iPhone:",
    index={
        "pixculler": dict(
            title="Blog PixCuller: ordinare le foto su Mac o PC",
            desc="Guide per ordinare migliaia di foto più in fretta su un grande schermo, confrontare scatti simili e liberare spazio su iPhone o Android da un Mac o un PC.",
            h1="Guide per ordinare le tue foto dal computer",
            intro="Perché un grande schermo cambia la velocità con cui ordini le foto e come sfruttarlo per liberare spazio su iPhone o su un telefono Android."),
    },
)

FAQ_PIXCULLER = dict(
    title="FAQ PixCuller: ordinare ed eliminare foto da Mac o PC",
    desc="Come ordinare migliaia di foto dal computer, confrontare scatti simili, liberare spazio su iPhone o Android da Mac o PC: risposte su PixCuller.",
    nav_home="PixCuller",
    h1="Domande e risposte",
    intro="Come ordinare le tue foto più in fretta dal computer, liberare spazio su iPhone o su un telefono Android da un Mac o PC, e cosa fa (e non fa mai) PixCuller con le tue foto.",
    qa=[
        ("Come fa PixCuller a sapere che una foto è già salvata sul mio computer?",
         "Aggiungi le cartelle dove tieni le foto (un disco, una chiavetta USB) in «Cartelle di backup». PixCuller cerca poi una copia identica di ogni foto in queste cartelle: stesso contenuto, non solo stesso nome. Le foto trovate hanno una cornice verde nella griglia e il menu offre due filtri, «Salvate» e «Non salvate». Le cartelle vengono ricordate e il controllo è veloce dalla seconda volta. Scegli le cartelle dove ordini davvero le foto invece di un intero disco: è molto più rapido. Una Live Photo conta come salvata se c'è anche il suo video (un'opzione permette di non controllarlo). Niente lascia il tuo computer."),
        ("Posso cercare le mie foto per luogo o per data?",
         "Sì. Scrivi un luogo, un paese, una data o un nome di file nella barra di ricerca: «Milano», «Italia», «agosto 2026», «11.02.2025». Il luogo viene dal GPS delle foto ed è trovato offline, quindi non viene inviato nulla. Un pulsante calendario filtra per periodo e la griglia può mostrare una sezione per giorno o restare compatta."),
        ("Come ordino le foto dell'iPhone dal computer, Mac o PC?",
         "Collega l'iPhone al computer con un cavo USB, sbloccalo e tocca Autorizza, poi apri <a href=\"{pc}\">PixCuller</a>: mostra il rullino in grande sullo schermo, poi lo raggruppa per viaggio e affianca gli scatti simili, così selezioni centinaia di foto in pochi clic. Guida passo passo: <a href=\"{post:sort-iphone-photos-on-mac-or-pc}\">su Mac e su PC Windows</a>."),
        ("Perché ordinare le foto sul computer invece che sull'iPhone?",
         "Un grande schermo mostra più foto contemporaneamente, mouse e tastiera ne selezionano centinaia in pochi secondi e confrontare gli scatti fianco a fianco è più facile che passare avanti e indietro. Ordinare un rullino di migliaia di foto richiede diverse sessioni sul telefono e una sessione molto più breve su un Mac o PC."),
        ("Che cos'è PixCuller?",
         "PixCuller è un'app desktop gratuita per Mac e Windows che mostra in grande le foto del telefono, o di una qualsiasi cartella, sullo schermo del computer, per vederle bene e ordinarle. Poi aiuta con il resto: foto raggruppate per viaggio, scatti simili fianco a fianco ed eliminazione in blocco di ciò che non vale la pena tenere. Legge il rullino di un iPhone o di un telefono Android tramite un cavo USB, o qualsiasi cartella di foto sul tuo computer, e funziona 100% sul dispositivo."),
        ("Come ordino rapidamente migliaia di foto?",
         "Apri la vista Viaggi: la tua libreria è raggruppata per viaggio con lo spazio occupato da ciascuno, così parti dal più pesante. All'interno di un viaggio, seleziona le foto in blocco, confronta quelle simili fianco a fianco e tieni lo scatto migliore di ogni gruppo. I filtri (viaggi di un solo giorno, luoghi esclusi come casa o lavoro, dimensione) restringono la ricerca."),
        ("Come libero spazio su iPhone da un Mac o PC?",
         "Collega il tuo iPhone via USB, apri PixCuller, seleziona i viaggi e le foto che non ti servono più e conferma. PixCuller le elimina direttamente tramite il cavo USB, da un Mac o da un PC Windows 10/11, a patto che Foto di iCloud sia disattivato. L'eliminazione è immediata e definitiva sull'iPhone, con una copia conservata per impostazione predefinita 30 giorni sul tuo computer."),
        ("Posso eliminare le foto dal mio iPhone direttamente dal computer?",
         "Sì. Con un iPhone, PixCuller elimina le foto direttamente tramite il cavo USB, da un Mac o da un PC Windows, senza nulla da acquistare. Due condizioni: Foto di iCloud è disattivato sull'iPhone (quando è attivo, Apple non consente questa eliminazione) e accetti che l'eliminazione sia immediata e definitiva sull'iPhone: le foto non passano da «Eliminati di recente». Per impostazione predefinita, PixCuller conserva per 30 giorni una copia di ogni elemento eliminato sul tuo computer, in una cartella «PixCuller Trash» dentro Immagini (una casella da spuntare al momento della conferma), così un errore si annulla importando di nuovo il file. Le Live Photo e le foto modificate sono gestite correttamente (tutte le loro versioni vengono eliminate insieme) e PixCuller mostra la versione modificata di una foto modificata. Se Foto di iCloud è attivo, disattivalo (Impostazioni > [il tuo nome] > iCloud > Foto) oppure elimina nell'app Foto dell'iPhone."),
        ("Eliminare da PixCuller è definitivo?",
         "Su un telefono, sì. Con un iPhone o un telefono Android, l'eliminazione tramite il cavo USB è immediata e definitiva sul telefono: le foto non passano da «Eliminati di recente» né dal cestino del telefono. Per impostazione predefinita, PixCuller conserva per 30 giorni una copia di ogni elemento eliminato sul tuo computer, in una cartella «PixCuller Trash» dentro Immagini (una casella da spuntare al momento della conferma), per poterlo importare di nuovo. In una cartella del tuo computer, i file vanno nel Cestino."),
        ("Come collego il mio iPhone a PixCuller?",
         "Usa un cavo USB, sblocca l'iPhone e tocca «Autorizza» quando richiesto. Su Mac non serve altro. Su Windows, installa la app gratuita Apple Devices dal Microsoft Store, che fornisce il driver con cui PixCuller può leggere l'iPhone."),
        ("Posso ordinare le foto di un telefono Android dal Mac o dal PC?",
         "Sì, tramite un cavo USB, da un Mac o da un PC Windows 10/11. Trovi la stessa vista Viaggi, lo stesso confronto fianco a fianco e la stessa eliminazione in blocco dell'iPhone. Sul telefono non serve installare nulla."),
        ("Come collego il mio telefono Android?",
         "Collega il telefono al computer con un cavo USB, sbloccalo e scegli «Trasferimento file» nella notifica USB. In PixCuller, clicca «Telefono Android», poi «Collega via USB». Guida: <a href=\"{post:sort-android-photos-on-mac-or-pc}\">su Mac e su PC Windows</a>."),
        ("Perché il mio Mac non vede il telefono Android?",
         "Verifica che il telefono sia sbloccato e che nella notifica USB sia scelto «Trasferimento file», poi in PixCuller clicca «Telefono Android» e «Collega via USB»."),
        ("Devo installare qualcosa sul telefono?",
         "No. PixCuller funziona da solo, senza nulla da installare sul telefono e senza bisogno di altre app. A un iPhone o a un telefono Android basta un cavo USB. Su Windows, per leggere un iPhone serve anche la app gratuita Apple Devices sul PC, dal Microsoft Store."),
        ("Cosa succede alle foto che elimino su un telefono Android?",
         "PixCuller le elimina direttamente tramite il cavo USB, dopo la tua conferma. L'eliminazione è immediata e definitiva: le foto non passano dal cestino del telefono. Per impostazione predefinita, PixCuller conserva per 30 giorni una copia di ogni elemento eliminato sul tuo computer, in una cartella «PixCuller Trash» dentro Immagini (una casella da spuntare al momento della conferma), così un errore si annulla."),
        ("Come trovo le foto duplicate in una cartella del Mac o del PC?",
         "Apri la cartella in PixCuller («Apri cartella», oppure trascinala sulla finestra). L'app esplora le sottocartelle, confronta il contenuto delle foto e applica lo stesso badge «≈ N» a copie esatte, raffiche e scatti quasi identici. Tieni il migliore di ogni gruppo e sposta il resto nel Cestino. Guida: <a href=\"{post:find-duplicate-photos-on-mac-or-windows}\">su Mac e su Windows</a>."),
        ("Posso usare PixCuller su foto salvate sul mio computer, non su un iPhone?",
         "Sì. Apri una cartella qualsiasi: PixCuller trova le foto simili al suo interno, mostra i badge su quelle simili e ti permette di confrontare ed eliminare."),
        ("Come trova PixCuller le foto simili?",
         "Confronta il contenuto delle tue foto, non i nomi dei file, quindi raffiche, scatti quasi identici e la stessa scena fotografata più volte finiscono nello stesso gruppo. Puoi confrontare fino a 6 foto fianco a fianco e tenere la più nitida e meglio inquadrata."),
        ("Come confronto le foto simili fianco a fianco?",
         "Seleziona un gruppo di foto simili e apri il confronto: fino a 6 foto vengono mostrate alla stessa dimensione, così puoi valutare messa a fuoco, espressioni e inquadratura. Tieni la migliore e seleziona le altre."),
        ("PixCuller funziona su Windows?",
         "Sì: Windows 10 e 11 (64 bit). Per leggere un iPhone serve la app gratuita Apple Devices dal Microsoft Store. L'app non è ancora firmata digitalmente, quindi Windows SmartScreen può mostrare un avviso al primo avvio: scegli «Ulteriori informazioni» e poi «Esegui comunque»."),
        ("Quali Mac supporta PixCuller?",
         "Mac con Apple Silicon. L'app è firmata e notarizzata da Apple, quindi si apre senza avvisi di sicurezza."),
        ("PixCuller è gratuito? C'è un abbonamento?",
         "Sì, PixCuller è gratuito, senza abbonamento e senza acquisti in-app. Sfogliare, confrontare, ordinare ed eliminare è gratuito, su un telefono come in una cartella del tuo computer."),
        ("PixCuller invia le mie foto a un server o al cloud?",
         "No. PixCuller funziona 100% sul dispositivo: nessun account, nessun cloud, nessuna foto, video o posizione viene mai inviata altrove. Il riconoscimento dei luoghi e il rilevamento delle foto simili avvengono sul tuo computer. Possono essere inviate solo statistiche d'uso anonime, disattivabili."),
        ("PixCuller modifica le mie foto originali?",
         "No. PixCuller legge le tue foto solo per mostrarle e confrontarle. L'unica modifica che fa è l'eliminazione che confermi tu."),
        ("Come nascondo casa e ufficio dalla vista dei viaggi?",
         "Aggiungili come luoghi esclusi: la vita quotidiana smette di comparire come viaggio e i tuoi veri viaggi risaltano."),
        ("Posso fare ordine dopo una vacanza dal computer?",
         "Sì, è l'uso tipico. Dopo un viaggio, collega il telefono, apri quel viaggio in PixCuller, confronta gli scatti simili, tieni il migliore di ciascuno ed elimina il resto."),
        ("Posso usare PixCuller per preparare un album fotografico o un backup?",
         "PixCuller ti aiuta a decidere cosa vale la pena tenere: ordina il viaggio, elimina i duplicati e gli scatti quasi identici, poi fai il backup o condividi ciò che resta."),
    ],
    footer_copy="© 2026 PixCuller. Sviluppato da Jeffrey Brignoli.",
    footer_privacy="Privacy", footer_kofi="Ko-fi",
)

BLOG = {
"pixculler": [
dict(slug="sort-iphone-photos-on-mac-or-pc",
     title="Come ordinare le foto dell'iPhone da Mac o PC ed eliminarle per liberare spazio",
     desc="Ordina le foto dell'iPhone da un Mac o da un PC Windows, elimina quelle che non servono e libera spazio via USB, con una copia di 30 giorni.",
     h1="Come ordinare le foto dell'iPhone da Mac o PC ed eliminarle per liberare spazio",
     body="""      <p class="answer">Sì: con un cavo USB puoi ordinare le foto dell'iPhone da un Mac o da un PC Windows ed eliminarle direttamente dal computer, a patto che Foto di iCloud sia disattivato. L'eliminazione è definitiva sull'iPhone, ma PixCuller ne conserva una copia per 30 giorni sul computer.</p>

      <p>Ordinare un rullino pieno sull'iPhone vuol dire ore di tocchi. Su un computer vedi molte più foto insieme, selezioni con il mouse e confronti gli scatti su un grande schermo. Ecco cosa offrono i due sistemi da soli e un metodo più rapido.</p>

      <h2>Con gli strumenti integrati</h2>
      <ul>
        <li><strong>Mac, Foto:</strong> importa una copia delle foto dell'iPhone. Utile come backup, ma non ti dice cosa eliminare sull'iPhone.</li>
        <li><strong>Mac, Acquisizione Immagine:</strong> elenca le foto dell'iPhone come semplici file, senza raggrupparle per viaggio né confrontare gli scatti simili.</li>
        <li><strong>Windows, app Foto:</strong> importa una copia delle foto dell'iPhone sul PC. Va bene per un backup, ma non ti aiuta a scegliere cosa eliminare.</li>
        <li><strong>Windows, Esplora file:</strong> mostra le foto dell'iPhone in cartelle come 100APPLE, con nomi come IMG_0001, senza viaggi né confronto degli scatti simili.</li>
      </ul>
      <p>Funzionano, ma con migliaia di foto scorri comunque un unico lungo elenco.</p>

      <h2>Su Mac: installa PixCuller</h2>
      <p><a href="{mac}">Scarica PixCuller per Mac</a> gratis (Apple Silicon): l'app è firmata e autenticata da Apple, quindi non compaiono avvisi di sicurezza. Non serve altro per leggere l'iPhone.</p>

      <h2>Su Windows: installa Apple Devices e PixCuller</h2>
      <p>Installa prima l'app gratuita Apple Devices dal Microsoft Store: Windows ne ha bisogno per leggere un iPhone. Poi installa PixCuller dal Microsoft Store oppure <a href="{win}">scaricandolo gratis</a> (Windows 10/11, 64 bit; <a href="{win_arm}">ARM64</a>). Il download non è ancora firmato, quindi SmartScreen può mostrare un avviso al primo avvio.</p>

      <h2>Collega, ordina ed elimina (Mac e Windows)</h2>
      <p><strong>1. Collega l'iPhone.</strong> Collegalo con un cavo USB, sbloccalo e tocca Autorizza.</p>
      <p><strong>2. Ordina un viaggio alla volta.</strong> La vista Viaggi raggruppa il rullino per data e luogo e mostra lo spazio occupato da ogni viaggio. Inizia dal più pesante.</p>
      {shot:trips|La vista Viaggi di PixCuller con il rullino dell'iPhone raggruppato per viaggio e lo spazio occupato da ciascuno}
      <p><strong>3. Confronta e seleziona.</strong> Le foto simili hanno un badge: aprine fino a sei fianco a fianco, tieni la migliore e seleziona le altre, insieme a screenshot e video pesanti che non ti servono.</p>
      {shot:compare|Sei foto quasi identiche mostrate fianco a fianco alla stessa dimensione per scegliere la migliore}
      <p><strong>4. Elimina in sicurezza.</strong> Con Foto di iCloud disattivato, PixCuller elimina le foto direttamente tramite il cavo USB. L'eliminazione è immediata e definitiva sull'iPhone: le foto non passano da «Eliminati di recente». Per impostazione predefinita, PixCuller conserva per 30 giorni una copia di ogni elemento eliminato sul tuo computer, in una cartella «PixCuller Trash» dentro Immagini, così un errore si annulla importando di nuovo il file. Se Foto di iCloud è attivo, disattivalo (Impostazioni > [il tuo nome] > iCloud > Foto) oppure elimina nell'app Foto dell'iPhone.</p>

      <h2>Da sapere</h2>
      <ul>
        <li>Tutto resta sul tuo computer e sul tuo iPhone: nessun account, nessun cloud, nessun invio.</li>
        <li>PixCuller non modifica mai gli originali ed elimina solo ciò che confermi.</li>
        <li>PixCuller è gratuito, e ordinare una cartella di foto già sul computer non ha mai limiti.</li>
      </ul>"""),
dict(slug="find-duplicate-photos-on-mac-or-windows",
     title="Come trovare foto duplicate e simili su Mac o Windows, ordinarle ed eliminarle",
     desc="Trova copie esatte, raffiche e scatti quasi identici nelle cartelle di Mac o PC, ordinale, tieni il migliore ed elimina il resto per liberare spazio.",
     h1="Come trovare foto duplicate e simili su Mac o Windows, ordinarle ed eliminarle",
     body="""      <p class="answer">Sì: PixCuller trova copie esatte, raffiche e scatti quasi identici nelle cartelle del Mac o del PC Windows, anche su dischi esterni, confrontando il contenuto e non i nomi dei file. Tieni la migliore di ogni gruppo ed elimina il resto per liberare spazio: i file selezionati vanno nel Cestino, quindi puoi ripristinarli.</p>

      <p>Anni di importazioni, schede della fotocamera, backup del telefono e vecchie copie lasciano le stesse foto sparse in tante cartelle. Alcune sono duplicati esatti, la maggior parte sono scatti quasi identici dello stesso momento. Ecco come trovarli, tenere la migliore e fare pulizia in sicurezza.</p>

      <h2>Cosa offrono Mac e Windows da soli</h2>
      <ul>
        <li><strong>Mac, Finder:</strong> ordinare una cartella per nome o dimensione aiuta a individuare le copie evidenti come «IMG_1234 copia.jpg», ma non due scatti diversi della stessa scena.</li>
        <li><strong>Mac, Foto:</strong> l'album Duplicati copre solo le foto già presenti nella libreria di Foto, non le altre cartelle né i dischi.</li>
        <li><strong>Windows, Esplora file:</strong> ordinare per nome, dimensione o data aiuta con le copie evidenti, ma non capisce che due file diversi mostrano la stessa scena.</li>
        <li><strong>Windows, app Foto:</strong> ottima per visualizzare e importare, ma senza uno strumento per trovare scatti simili e scegliere il migliore.</li>
      </ul>

      <h2>Su Mac: installa PixCuller</h2>
      <p><a href="{mac}">Scaricalo gratis</a> per Apple Silicon: l'app è firmata e autenticata da Apple. Non tocca la libreria di Foto.</p>

      <h2>Su Windows: installa PixCuller</h2>
      <p>Scaricalo gratis <a href="{win}">per Windows 10 o 11</a> (64 bit; <a href="{win_arm}">ARM64</a>), oppure dal Microsoft Store. Il download non è ancora firmato, quindi SmartScreen può mostrare un avviso al primo avvio.</p>

      <h2>Trova, ordina ed elimina (Mac e Windows)</h2>
      <p><strong>1. Apri la cartella.</strong> Clicca su «Apri cartella» oppure trascina una cartella sulla finestra. Le sottocartelle e i dischi esterni sono inclusi.</p>
      <p><strong>2. Guarda i badge.</strong> PixCuller confronta il contenuto delle foto, non i nomi: copie esatte, raffiche e scatti quasi identici ricevono lo stesso badge «≈ N».</p>
      {shot:grid|La griglia di PixCuller con il badge «≈ N» sulle copie esatte e sugli scatti quasi identici}
      <p><strong>3. Tieni la migliore.</strong> Apri un gruppo per confrontare fino a sei foto fianco a fianco, tieni la più nitida e seleziona le altre.</p>
      {shot:compare|Un gruppo di duplicati aperto nel confronto fianco a fianco, con la foto più nitida da tenere}
      <p><strong>4. Elimina in sicurezza.</strong> I file selezionati vanno nel Cestino (di Mac o di Windows): se cambi idea, «Ripristina» li rimette al loro posto.</p>

      <h2>Quale tenere in un gruppo</h2>
      <p>Con scatti quasi identici affiancati, giudicali in questo ordine:</p>
      <ol>
        <li><strong>Nitidezza.</strong> Ingrandisci gli occhi o il soggetto principale. Un soggetto sfocato è da scartare.</li>
        <li><strong>Espressioni.</strong> Occhi aperti, sorrisi naturali, nessuno a metà di un battito di ciglia.</li>
        <li><strong>Inquadratura.</strong> Niente di tagliato, uno sfondo pulito, l'orizzonte dritto.</li>
        <li><strong>Momento.</strong> Se due scatti si equivalgono, tieni quello che sembra più vivo. Nel dubbio, tienine due.</li>
      </ol>

      <h2>Da sapere</h2>
      <ul>
        <li>Sono supportati JPEG, HEIC, PNG, TIFF, WebP e file RAW (CR2, CR3, NEF, ARW, RAF, ORF, RW2, DNG), oltre ai video MOV e MP4. Su Windows, per le anteprime HEIC servono le Estensioni immagine HEIF gratuite di Microsoft.</li>
        <li>Le foto sono datate in base ai dati EXIF, quindi anche le cartelle copiate restano ordinate per il giorno dello scatto.</li>
        <li>Ordinare una cartella è gratis e senza limiti. Tutto funziona sul tuo computer: nessun account, nessun invio.</li>
        <li>Su Mac, le librerie di Foto e i pacchetti di app dentro la cartella vengono ignorati, così PixCuller non entra mai nei file di un'altra app.</li>
      </ul>"""),
dict(slug="sort-photo-folder-external-drive",
     title="Come ordinare una grande cartella di foto su Mac o PC ed eliminare le quasi copie",
     desc="Vecchi backup, schede SD, un disco esterno pieno di foto: un metodo per ordinare migliaia di file per viaggio, eliminare le quasi copie e liberare spazio.",
     h1="Come ordinare una grande cartella di foto, o un intero disco esterno, ed eliminare il superfluo",
     body="""      <p class="answer">Sì: puoi ordinare una cartella enorme o un intero disco esterno in una sola sessione, aprendo la cartella principale in PixCuller su Mac o su PC Windows. I file confermati vanno nel Cestino, quindi un errore si può annullare finché non lo svuoti.</p>

      <p>Ce l'abbiamo tutti: una cartella chiamata «Foto da ordinare», un vecchio backup del telefono, un disco esterno riempito in dieci anni. Migliaia di file, nessun ordine, tante quasi copie. Ecco un metodo per sistemare tutto in una sola sessione.</p>

      <h2>1. Apri tutta la cartella in una volta</h2>
      <p>Non andare cartella per cartella. Apri la cartella principale in <a href="{pc}">PixCuller</a> («Apri cartella», oppure trascinala sulla finestra): le sottocartelle sono incluse e ogni foto è datata in base ai dati EXIF, non al giorno in cui è stata copiata.</p>

      <h2>2. Lascia emergere i viaggi</h2>
      <p>La vista Viaggi raggruppa le foto per data e luogo e mostra lo spazio occupato da ciascun gruppo. Dieci anni di file diventano un elenco di viaggi ed eventi, e parti dal più pesante.</p>
      {shot:trips|La vista Viaggi di PixCuller con dieci anni di foto di una cartella raggruppati in viaggi ed eventi}

      <h2>3. Riduci le quasi copie</h2>
      <p>Raffiche, scatti ripetuti e copie della stessa foto hanno un badge «≈ N». Confrontane fino a sei fianco a fianco, tieni la migliore e seleziona le altre. Questo passaggio da solo spesso elimina buona parte dei file.</p>
      {shot:compare|Il confronto fianco a fianco di scatti ripetuti trovati in una grande cartella di foto}

      <h2>4. Seleziona gli scarti più ovvi</h2>
      <p>Screenshot, foto mosse, video accidentali: selezionali man mano. Nulla viene eliminato finché non confermi.</p>

      <h2>5. Elimina in sicurezza</h2>
      <p>I file confermati vanno nel Cestino su Mac o nel Cestino di Windows, quindi un errore si può annullare. Svuotalo quando sei sicuro.</p>

      <h2>Perché un computer è più veloce di un telefono</h2>
      <ul>
        <li><strong>Più foto sullo schermo:</strong> decine di foto insieme invece di poche.</li>
        <li><strong>Selezione precisa:</strong> con mouse e tastiera selezioni centinaia di foto in pochi secondi.</li>
        <li><strong>Confronto vero:</strong> foto simili una accanto all'altra, a una dimensione in cui si vedono nitidezza ed espressioni.</li>
      </ul>

      <h2>Consigli per una lunga sessione</h2>
      <ul>
        <li>Procedi un viaggio alla volta, invece di scorrere tutta la libreria, ed elimina alla fine di ogni viaggio per vedere i progressi.</li>
        <li>Nascondi i luoghi che non ti interessano (casa, lavoro) per far risaltare i viaggi veri, e filtra per dimensione per trovare i file pesanti.</li>
        <li>Decidi in fretta: se due scatti si somigliano, tienine uno.</li>
      </ul>

      <h2>Da sapere</h2>
      <ul>
        <li>I file RAW delle fotocamere (CR2, CR3, NEF, ARW, RAF, ORF, RW2, DNG) sono supportati insieme a JPEG, HEIC, PNG e video.</li>
        <li>Ordinare le cartelle è gratis e senza limiti, su Mac (<a href="{mac}">download</a>) e Windows (<a href="{win}">download</a>).</li>
        <li>I tuoi originali non vengono mai modificati: l'unica modifica di PixCuller è l'eliminazione che confermi.</li>
      </ul>"""),
dict(slug="sort-android-photos-on-mac-or-pc",
     title="Come ordinare le foto del tuo Android da Mac o PC ed eliminarle per liberare spazio",
     desc="Collega il telefono Android via USB a un Mac o a un PC Windows, ordina le foto su un grande schermo ed elimina ciò che non serve per liberare spazio.",
     h1="Come ordinare le foto del tuo Android da Mac o PC ed eliminarle per liberare spazio",
     body="""      <p class="answer">Sì: collegando il telefono Android con un cavo USB in modalità «Trasferimento file», puoi ordinare le foto da un Mac o da un PC Windows ed eliminarle direttamente dal computer con PixCuller. L'eliminazione è definitiva sul telefono, ma per impostazione predefinita ne resta una copia di 30 giorni sul computer.</p>

      <p>Collegare un telefono Android a un computer non basta per ordinare un grande rullino: gli strumenti integrati ti lasciano a scorrere un unico lungo elenco di nomi di file. Eppure un computer è il posto migliore per ordinare, con uno schermo ampio, un mouse e il confronto fianco a fianco. Ecco cosa funziona.</p>

      <h2>Cosa offrono Mac e Windows da soli</h2>
      <ul>
        <li><strong>Mac, Acquisizione Immagine:</strong> può vedere il telefono se scegli «Trasferisci foto» (PTP) nella notifica USB, ma solo come elenco piatto di file, senza raggruppamenti e senza confronto tra scatti simili.</li>
        <li><strong>Mac, Android File Transfer di Google:</strong> non è più mantenuto e comunque si limita a copiare file.</li>
        <li><strong>Windows, Esplora file:</strong> dopo aver scelto «Trasferimento file» sul telefono, la sua cartella DCIM compare come semplici file. Da lì puoi eliminare, ma senza raggruppamenti e senza confronto tra scatti simili.</li>
        <li><strong>Windows, app Foto:</strong> importa una copia sul PC. Un buon backup, ma non ti dice cosa togliere dal telefono.</li>
        <li><strong>Windows, Collegamento al telefono:</strong> mostra solo le foto recenti, una alla volta.</li>
        <li><strong>Caricamento nel cloud:</strong> inviare tutto a un servizio online solo per ordinare è lento, consuma il tuo piano dati e mette le tue foto sul server di qualcun altro.</li>
      </ul>

      <h2>Su Mac: installa PixCuller</h2>
      <p><a href="{mac}">Scarica PixCuller per Mac</a> gratis (Apple Silicon). Sul telefono non serve installare nulla.</p>

      <h2>Su Windows: installa PixCuller</h2>
      <p>Scaricalo gratis <a href="{win}">per Windows 10 o 11</a> (64 bit; <a href="{win_arm}">ARM64</a>), oppure dal Microsoft Store. Il download non è ancora firmato, quindi SmartScreen può mostrare un avviso al primo avvio. Sul telefono non serve installare nulla.</p>

      <h2>Collega, ordina ed elimina (Mac e Windows)</h2>
      <p><strong>1. Collega il telefono.</strong> Collegalo con un cavo USB, sbloccalo e scegli «Trasferimento file» nella notifica USB.</p>
      <p><strong>2. Connettiti.</strong> In PixCuller, clicca «Telefono Android», poi «Collega via USB».</p>
      {shot:android|La schermata di PixCuller per collegare un telefono Android via USB con il pulsante «Collega via USB»}
      <p><strong>3. Ordina un viaggio alla volta.</strong> La vista Viaggi raggruppa il rullino per data e luogo, con lo spazio occupato da ogni viaggio. Le foto simili hanno un badge: confrontane fino a sei fianco a fianco, tieni la migliore, seleziona le altre, insieme a screenshot e video pesanti.</p>
      {shot:trips|La vista Viaggi di PixCuller con il rullino del telefono Android raggruppato per viaggio}
      <p><strong>4. Elimina in sicurezza.</strong> Clicca Elimina e conferma. PixCuller elimina le foto direttamente tramite il cavo: l'eliminazione è immediata e definitiva sul telefono (le foto non passano dal suo cestino), ma per impostazione predefinita PixCuller conserva per 30 giorni una copia di ogni elemento eliminato sul tuo computer, in una cartella «PixCuller Trash» dentro Immagini, così puoi rimediare a un errore.</p>

      <h2>Mi serve Google One?</h2>
      <p>L'archiviazione nel cloud è un buon backup, ma conserva tutto, doppioni compresi. Se fai pulizia prima, ti serve meno spazio, sul telefono e nel cloud.</p>

      <h2>Da sapere</h2>
      <ul>
        <li>Tutto resta sul tuo computer e sul tuo telefono: nessun account, nessun cloud, nessun invio.</li>
        <li>PixCuller non modifica mai gli originali ed elimina solo ciò che confermi.</li>
        <li>Eliminare da Esplora file è definitivo e non conserva alcuna copia; PixCuller conserva per impostazione predefinita la copia di 30 giorni sul computer.</li>
        <li>PixCuller è gratuito, senza abbonamento, e ordinare una cartella sul computer funziona allo stesso modo.</li>
        <li>Hai anche un iPhone? Anche lui si collega al computer con un cavo USB.</li>
      </ul>"""),
],
}
