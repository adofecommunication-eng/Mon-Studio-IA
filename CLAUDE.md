# Mon Studio IA — mémoire du projet

## Le client et sa façon de travailler
- Entrepreneur chrétien, dirigeant d'**ADOFE COMMUNICATION** (agence de communication 360°, Abidjan). Répondre en **français**, avec un ton chaleureux. Une bénédiction en fin de message est appréciée.
- Il veut un rendu **professionnel, pas « générique »**. Ce qui sent le généré automatiquement (sons synthétiques, effets standards) est refusé.
- Il donne des retours **précis, à la seconde** : les appliquer à la lettre, sans rien changer d'autre (« ne fais pas n'importe quoi »). Si une consigne est ambiguë, dire clairement comment on l'interprète et lister exactement ce qui a changé.
- Légendes pour les réseaux sociaux : **5 hashtags maximum**.
- Il aime le motion design très dynamique et les finals cinématiques (travelling à la Nolan, révélation, transition magique, « applaudissements »).

## Client : JE VEUX LOCATION (location de véhicules, Abidjan)
- **Contact :** (+225) 07 08 49 69 01
- **Charte :** orange en dégradé `#FF7A12 → #E02A02` (accent texte `#FF5A0A`), noir `#111`, blanc. Police **Inter** (Black / ExtraBold / ExtraBold Italic pour les titres).
- **Logo détouré :** `livrables/je-veux-location/source-video/assets/logo.png`

### Mitsubishi Pajero 7 places (noir, plaque « B62 ») — tarifs en vigueur
| | Avec chauffeur | Sans chauffeur |
|---|---|---|
| Dans Abidjan | 60.000 FCFA / jour | 50.000 FCFA / jour |
| Hors Abidjan | 80.000 FCFA / jour | 70.000 FCFA / jour |
(Ce sont les anciens prix +10 000 FCFA, à sa demande.)

## Livrables (dossier `livrables/je-veux-location/`)
- `pajero-7-places-tarifs-4k.jpg` : affiche 3920×4320, textes redessinés en vectoriel (script : `source-video/build_affiche_4k.py`). L'original est `affiche-originale.jpg`.
- `script-voix-off-pajero.md` : script de la voix off (40 s + version 15 s).
- **Vidéo pub validée par le client (« bravooo ») : `pub-pajero-7-places-motion-v4.mp4`**, 1080×1920, 30 i/s, 47,8 s. Les versions v1 à v3 sont des étapes intermédiaires.
- **Version courte 15 s : `pub-pajero-7-places-15s.mp4`**, 1080×1920. Même rendu que la v4, réassemblé par `render15.js` (page `index.html?short`) : Pajero 0–5,8 s → interrupteur 5,8–8,45 s → contact 8,45–13,9 s → logo final accéléré 13,9–15 s. La voix off est montée à partir de l'enregistrement complet (passages : « Le Mitsubishi Pajero… vrai 4x4 », « Avec ou sans chauffeur… », « Contactez-nous… »). Les prix sont affichés à l'écran (« dès 50.000 FCFA/jour »). Son : `audio15.py`.
- `liste-effets-sonores.md` : cue sheet de la v1 (obsolète côté sons, utile pour les minutages).

## Vidéo v4 — comment elle est fabriquée
- **Style :** inspiré d'une vidéo de référence fournie par le client (agence Headlines) : texte révélé mot par mot avec flou, cartes 3D, compteurs, transitions plein écran. Le tout est adapté en orange/noir.
- **Image :** `source-video/index.html` (fonction `render(t)` déterministe) → `node render.js frames <début> <fin>` (Playwright, 4 processus en parallèle) → images JPG → ffmpeg (libx264 crf 17).
- **Synchronisation :** la voix off démarre à 0,3 s (`OFF`). Les temps du code sont en « temps voix ». Temps vidéo = temps voix + 0,3.
- **Scènes :** intro sombre + logo (0 s) · pastilles Business/Mariage/Cérémonie/Voyage · Pajero + Espace/Confort/Puissance + badge 4x4 · route Abidjan → intérieur · interrupteur avec/sans chauffeur · compteurs de prix Dans/Hors Abidjan · logo « Votre route, notre engagement » · contact (numéro chiffre par chiffre) · **FINAL** (35,6 s → 47,8 s) : travelling Nolan (couloir 3D, effet de vitesse, poussières, rayons, titres « CHAQUE ROUTE / CACHE UNE HISTOIRE / ÉCRIVEZ LA VÔTRE ») → révélation du Pajero (bandes cinéma, phares, halo de lumière) → 6 500 particules qui forment le logo (passage de la nuit au jour) → onde de choc, rayons de soleil, braises, numéro.
- **Son :** `source-video/audio4.py` génère les effets, puis mixage ffmpeg : voix + musique (baissée automatiquement sous la voix) + effets, normalisé à -14 LUFS.
  - **Musique du client :** `audio-client/musique-beach.mp3`, lue à partir de 5,01 s du morceau, pour que sa reprise avec tous les instruments (44,91 s du morceau) tombe sur la révélation (39,9 s de la vidéo). Filtre progressif et silence juste avant la révélation.
  - **Effets du client gardés** (fichier `audio-client/sfx1.mp3`) : impacts à 0,55 s, 5,66 s et 17,75 s ; **son des montants** (compteurs + ding, il l'aime) ; clics du numéro 30–35 s ; scintillement 34,9 s ; tic-tac 35,7–38 s ; balayage des phares 40,55 s ; éléments de 16–18 s.
  - **Le client a refusé mes whoosh synthétisés.** Les plages 2–5, 6–16, 18–19, 20–23, 26–30, 38–40 et 41–48 s utilisent ses 5 whoosh (`audio-client/w1…w5`) :
    - w1 (vif) : apparitions rapides
    - w2 (souffle) : glissements et passages de caméra
    - w3 (grave, large) : 4x4, entrée du final, révélation, formation du logo
    - w4 (montée) : carré orange, cercle noir, cercle orange
    - w5 (passage qui enfle) : accélération du travelling, tourbillon des particules

## Points en attente
1. Les photos « tout-terrain » (`assets/off1.jpg`, `off2.jpg`) montrent un Pajero **gris à plaque sud-africaine** : il faut les remplacer par des photos du vrai véhicule noir du client.
2. La transcription de la voix off a entendu « Pajiro », « Je veux l'occasion » et « Or Abidjan » : faire vérifier la prononciation et réenregistrer si besoin.
3. Licences d'usage publicitaire de la musique et des effets à confirmer par le client.
4. Déclinaisons proposées : (15 s faite) format carré 1:1, autres véhicules (même base, changer photos, prix et nom).
