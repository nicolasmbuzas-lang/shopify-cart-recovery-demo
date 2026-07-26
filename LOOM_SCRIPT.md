# Loom Demo Script — AI Abandoned Cart Recovery Agent (Shopify)

Target length: **90 seconds**. Tight and punchy — the first 5 seconds decide
whether the viewer keeps watching, so lead with the problem, not a greeting.
Practice reading it out loud once or twice before recording so the pacing feels
natural, not rushed.

Recording checklist before you hit record:
- [ ] Terminal font size increased (readable on a small Loom window)
- [ ] Close unrelated tabs/apps, clean desktop
- [ ] `abandoned_checkouts.csv` open in a code editor tab, ready to show
- [ ] Terminal ready in the project folder, `recovery_emails.csv` deleted or renamed so the run visibly regenerates it live
- [ ] GitHub repo page open in a browser tab for the end

---

## ENGLISH VERSION (Upwork)

**[0:00–0:10] Hook + problem (screen: `abandoned_checkouts.csv` open)**

> "Hi, I'm Nicolas. Here are six abandoned Shopify checkouts — different cart
> values, some new customers, some returning. Sending the same generic
> recovery email to all of them leaves money on the table."

**[0:10–0:40] Live run (screen: terminal, run `python cart_recovery.py`)**

> "This agent reads each abandoned checkout, has Claude segment it, assign a
> recovery priority, pick an incentive, and draft a personalized email. Let's
> run it live."
>
> *(let the terminal output print, narrate over it)*
>
> "In a few seconds, all six carts are processed and ranked by priority."

**[0:40–0:55] The result (screen: open `recovery_emails.csv`, scroll)**

> "Here's the output, highest priority first. Marie's $312 cookware set — a
> returning customer — gets priority 9 and free shipping. Tariq's $15 phone
> case gets a lighter touch. No one wastes a big discount on a small cart."

**[0:55–1:15] Why this matters (extensibility)**

> "This is a CSV demo, but the same code connects directly to a live Shopify
> store's Admin API — I've already built and tested that integration. In
> production, this runs on a schedule and emails or texts customers
> automatically, no spreadsheet involved."

**[1:15–1:30] Call to action (screen: GitHub repo page)**

> "Full code's on my GitHub, link below. If your store is losing sales to
> abandoned carts and you're sending the same email to everyone, this is
> exactly what I build — message me and let's talk."

---

## VERSION FRANÇAISE (Malt / ComeUp)

**[0:00–0:10] Accroche + problème (écran : `abandoned_checkouts.csv` ouvert)**

> « Bonjour, je suis Nicolas. Voici six paniers Shopify abandonnés — des
> valeurs différentes, des nouveaux clients, des clients fidèles. Envoyer le
> même email générique à tout le monde, c'est de l'argent laissé sur la
> table. »

**[0:10–0:40] Exécution en direct (écran : terminal, lancer `python cart_recovery.py`)**

> « Cet agent lit chaque panier abandonné, le fait segmenter par Claude, lui
> attribue une priorité de relance, choisit une incitation, et rédige un
> email personnalisé. On le lance en direct. »
>
> *(laisser défiler la sortie terminal, commenter par-dessus)*
>
> « En quelques secondes, les six paniers sont traités et classés par
> priorité. »

**[0:40–0:55] Le résultat (écran : ouvrir `recovery_emails.csv`, défiler)**

> « Voici le résultat, du plus prioritaire au moins prioritaire. Le panier de
> Marie — un set de casseroles à 312$, cliente fidèle — obtient une priorité
> 9 et la livraison gratuite. Le panier de Tariq, une coque à 15$, reçoit une
> approche plus légère. Aucune grosse remise gaspillée sur un petit panier. »

**[0:55–1:15] Pourquoi c'est utile (extensibilité)**

> « C'est une démo en CSV, mais le même code se connecte directement à
> l'API Admin d'une vraie boutique Shopify — cette intégration est déjà
> construite et testée. Chez un client, ça tourne automatiquement selon un
> planning, sans passer par un tableur. »

**[1:15–1:30] Appel à l'action (écran : page GitHub du dépôt)**

> « Le code complet est sur mon GitHub, lien en description. Si votre
> boutique perd des ventes à cause des paniers abandonnés et que vous
> envoyez le même email à tout le monde, c'est exactement ce que je conçois
> — contactez-moi pour en discuter. »
