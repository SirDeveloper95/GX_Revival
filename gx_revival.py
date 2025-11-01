import streamlit as st

# 🔒 Liste di carte regolamentate
proibite = {"yata-garasu", "imperial order", "painful choice", "magical scientist", "fiber jar",
    "butterfly dagger – elma", "chaos emperor dragon – envoy of the end", "victory dragon",
    "harpie's feather duster", "change of heart", "nightmare mirage", "raigeki", "last turn",
    "time seal", "dark hole", "cyber jar"}  # Inserisci qui la lista delle carte proibite
limitate = {"mirror force", "cyber-stein", "heavy storm", "delinquent duo", "pot of greed",
    "dark magician of chaos", "last will", "giant trunade", "black luster soldier – envoy of the beginning",
    "solemn judgment", "reinforcement of the army", "premature burial", "snatch steal",
    "book of moon", "scapegoat", "mirror wall", "ring of destruction", "call of the haunted",
    "torrential tribute", "nobleman of crossout", "sangan", "sinister serpent", "tribe-infecting virus",
    "tsukuyomi", "morphing jar", "card trooper", "brain control", "enemy controller", "heavy slump",
    "exodia the forbidden one", "right arm of the forbidden one", "left arm of the forbidden one",
    "right leg of the forbidden one", "left leg of the forbidden one", "elemental hero stratos",
    "marshmallon", "gorz the emissary of darkness", "rescue cat", "neo-spacian grand mole",
    "treeborn frog", "advanced ritual art", "foolish burial", "gravity bind", "level limit - area b",
    "mind control", "reasoning", "instant fusion", "overload fusion", "gold sarcophagus",
    "ojama trio", "future fusion", "destiny draw", "card destruction", "sniper hunter",
    "united we stand", "crush card virus", "mind crush", "wall of revealing light", "trap hole",
    "green baboon, defender of the forest", "breaker the magical warrior", "destiny hero - disk commander",
    "destiny hero - plasma", "monster reborn", "graceful charity", "morphing jar #2", "pot of avarice",
    "ekibyo drakmord", "heart of the underdog"}  # Inserisci qui la lista delle carte limitate
semilimitate = {"metamorphosis", "d.d. warrior lady", "magician of faith", "spirit reaper", "sakuretsu armor",
    "bottomless trap hole", "royal decree", "allure of darkness", "solar recharge",
    "charge of the light brigade", "lumina, lightsworn summoner", "honest", "necro gardna",
    "caius the shadow monarch", "raiza the storm monarch", "limiter removal", "magic cylinder",
    "demise, king of armageddon", "destiny hero - malicious", "chaos sorcerer", "jinzo",
    "dark armed dragon"}  # Inserisci qui la lista delle carte semi-limitate

# 🌟 Carte premianti suddivise per categoria
brocche = {"ebon magician curran", "nemuriko", "karate man", "silver fang", "red archery girl",
    "jigen bakudan", "dragon capture jar", "two-pronged attack", "uraby", "meda bat",
    "dissolverock", "dragon treasure", "legendary sword", "sogen", "forest", "wasteland",
    "destroyer golem", "ryu-kishin powered", "saggi the dark clown", "queen's double",
    "ojama king", "ojama yellow", "ojama black", "ojama green", "ojama country",
    "volcanic rat", "volcanic hammerer", "volcanic blaster", "volcanic scattershot",
    "arcana force i - the magician", "arcana force iii - the empress", "arcana force iv - the emperor",
    "arcana force vi - the lovers", "gyroid", "cycroid", "blazing hiita", "storming wynn",
    "raging eria", "avalanching aussa", "ancient gear", "ancient gear cannon", "ancient gear explosive",
    "cyber kirin", "cyber tutu", "cyber etoile", "feral imp", "kuriboh", "elemental hero avian",
    "elemental hero bubbleman", "elemental hero burstinatrix", "destiny hero - captain tenacious",
    "destiny hero - blade master", "destiny hero - departed", "destiny hero - doom lord",
    "dark magician", "dark magician girl", "red-eyes black dragon"}  # +0.06
bidone = {"shining angel", "sonic bird", "airknight parshath", "toll", "dark factory of mass production",
    "senju of the thousand hands", "manju of the ten thousand hands", "steamroid",
    "thunder nyan nyan", "blue-eyes white dragon", "destiny hero - defender", "elemental hero clayman"}   # +0.02
pippe = {"castle walls", "time wizard", "baby dragon", "lady of faith", "mushroom man #2",
    "cocoon of evolution", "blast with chain", "the dragon dwelling in the cave",
    "convulsion of nature", "ready for intercepting", "wroughtweiler", "polymerization",
    "hero signal", "a hero emerges", "reload", "feather shot", "bubble shuffle",
    "spark blaster", "burst return", "elemental hero neos", "elemental hero sparkman",
    "elemental hero wildheart", "elemental hero bladedge", "destiny hero - dogma",
    "destiny hero - dasher", "destiny hero - dreadmaster", "destiny hero - double dude",
    "neo-spacian aqua dolphin", "flare scarab", "air hummingbird",
    "crystal beast ruby carbuncle", "amethyst cat", "cobalt eagle", "arcana force 0 - the fool",
    "toon summoned skull", "toon gemini elf", "toon mermaid", "manga ryu-ran",
    "summoned skull", "basic insect", "armed ninja", "spirit of the harp", "stone ogre grotto",
    "sonic duck", "kojikocy", "celtic guardian"}    # +0.04

# 📌 Funzione di normalizzazione
def normalize(card):
    return card.strip().lower()

# 🧮 Funzione di calcolo del moltiplicatore
def calcola_moltiplicatore(deck):
    deck_norm = [normalize(c) for c in deck]
    errori = [c for c in deck_norm if c in proibite]
    if errori:
        return None, f"Carte proibite rilevate: {', '.join(errori)}", {}

    count_limitate = sum(deck_norm.count(c) for c in limitate)
    count_semilimitate = sum(deck_norm.count(c) for c in semilimitate)

    penalita = count_limitate * -0.035 + count_semilimitate * -0.021

    count_brocche = sum(deck_norm.count(c) for c in brocche)
    count_bidone = sum(deck_norm.count(c) for c in bidone)
    count_pippe = sum(deck_norm.count(c) for c in pippe)

    bonus = count_brocche * 0.06 + count_bidone * 0.02 + count_pippe * 0.04

    moltiplicatore = round(1 + penalita + bonus, 2)

    dettagli = {
        "Carte Limitate": count_limitate,
        "Carte Semi-limitate": count_semilimitate,
        "Brocche": count_brocche,
        "Bidone": count_bidone,
        "Pippe": count_pippe,
        "Moltiplicatore Finale": moltiplicatore
    }

    return moltiplicatore, None, dettagli

# 🖥️ Interfaccia Streamlit
st.title("🃏 GX Revival – Verifica Deck")
st.markdown("Inserisci il tuo nome e il file .ydk del tuo deck. Buon Torneo Malandrino!")

nome = st.text_input("Nome giocatore")
deck_input = uploaded_file = st.file_uploader("📁 Carica il tuo mazzo in formato .ydk", type=["ydk"])

# 📥 Funzione per leggere file .ydk ed estrarre solo il main deck
import json

def carica_mappa_id_nome(percorso="cards.json"):
    with open(percorso, "r", encoding="utf-8") as f:
        dati = json.load(f)
    return {str(carta["id"]): carta["name"] for carta in dati["data"]}

def estrai_main_deck(uploaded_file):
    id_to_name = carica_mappa_id_nome()
    deck = []
    sezione = None

    righe = uploaded_file.getvalue().decode("utf-8").splitlines()

    for riga in righe:
        riga = riga.strip()
        if riga == "#main":
            sezione = "main"
        elif riga == "#extra" or riga == "#side":
            sezione = None
        elif riga and not riga.startswith("#") and sezione == "main":
            nome_carta = id_to_name.get(riga, f"[ID sconosciuto: {riga}]")
            deck.append(nome_carta)
    return deck

if uploaded_file:
    deck = estrai_main_deck(uploaded_file)
    st.success(f"Mazzo caricato correttamente: {len(deck)} carte nel main deck.")
    if st.button("Verifica Deck"):
        moltiplicatore, errore, dettagli = calcola_moltiplicatore(deck)
        if errore:
            st.error(errore)
        else:
            st.markdown(f"**👤 Giocatore:** {nome}")
            st.markdown(f"**📦 Numero carte nel deck:** {len(deck)}")
            st.markdown("**📝 Lista carte inserite:**")
            st.code("\n".join(deck))
            st.markdown("**📊 Risultati Analisi:**")
            for k, v in dettagli.items():
                st.write(f"- {k}: {v}")

if st.button("Verifica Deck"):
    deck = deck_input.splitlines()
    moltiplicatore, errore, dettagli = calcola_moltiplicatore(deck)

    if errore:
        st.error(errore)
    else:
        st.success("Deck verificato correttamente!")
        st.markdown(f"**👤 Giocatore:** {nome}")
        st.markdown(f"**📦 Numero carte nel deck:** {len(deck)}")
        st.markdown("**📝 Lista carte inserite:**")
        st.code("\n".join(deck))

        st.markdown("**📊 Risultati Analisi:**")
        for k, v in dettagli.items():
            st.write(f"- {k}: {v}")
