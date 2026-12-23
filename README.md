<h1 align="center">Rigify For UE</h1>

<p align="center">
  <b>Un control rig Rigify pour les MetaHumans et les squelettes Unreal, dans Blender.</b><br>
  Animez avec l'IK/FK de Rigify, gardez le squelette UE intact, exportez l'animation vers Unreal.
</p>

<p align="center">
  <a href="https://github.com/ThomasDM40-dev/rigify-for-ue-releases/releases/latest"><img src="https://img.shields.io/badge/version-0.9.10-1c7ed6" alt="Version 0.9.10"></a>
  <img src="https://img.shields.io/badge/Blender-4.2%2B-e87d0d?logo=blender&logoColor=white" alt="Blender 4.2+">
  <img src="https://img.shields.io/badge/Unreal-MetaHuman-313131?logo=unrealengine&logoColor=white" alt="MetaHuman">
  <img src="https://img.shields.io/badge/licence-GPL--3.0-5d6470" alt="GPL-3.0">
</p>

<p align="center">
  <a href="https://github.com/ThomasDM40-dev/rigify-for-ue-releases/releases/download/v0.9.10/rigify_for_ue-0.9.10.zip?repository=https%3A%2F%2Fraw.githubusercontent.com%2FThomasDM40-dev%2Frigify-for-ue-releases%2Fmain%2Findex.json&blender_version_min=4.2.0"><img src="https://img.shields.io/badge/%E2%87%A9%20Glisser%20dans%20Blender-install-1c7ed6?style=for-the-badge&logo=blender&logoColor=white" alt="Glisser dans Blender"></a><br>
  <sub>Glissez ce bouton dans la fenêtre de Blender : Blender propose d'ajouter le dépôt, puis installe l'add-on.
  Les mises à jour arrivent ensuite toutes seules.</sub>
</p>

## Ce que fait l'add-on

Tout se trouve dans l'onglet **Rigify UE** de la barre latérale de la vue 3D.

| | |
|---|---|
| **Control rig** | Génère un rig Rigify (IK/FK, stretch, pole, snapping) calé sur le squelette MetaHuman / UE, sans toucher aux os du squelette. |
| **Animation** | Import d'animations FBX (squelette UE ou **Mixamo**), bake sur le squelette, export FBX prêt pour Unreal (corps et visage). |
| **Character Builder** | Glissez un `CharacterAssemblyManifest.json` dans Blender : peau, cheveux (grooms Alembic en courbes), vêtements, physique, éclairage HDRI et caméra sont assemblés directement. |
| **Marvelous Designer** | Export du personnage complet en FBX (cm), puis **Send to Marvelous** : Marvelous s'ouvre et son plug-in *Rigify For UE - Dress* habille le personnage avec des vêtements `.zprj` (ex. CLO-SET Connect), placés et mis à sa taille. **Selected Meshes to Fabric** transforme en tissu des mesh de Blender (cape, manteau, jupe). |
| **Face Engine** | Face board et bibliothèque de poses, RigLogic, éditeurs (mesh, raw, shape keys, RBF, swing/twist), sauvegardes et export DNA. |

## Installation

**Le plus simple :** glissez le bouton bleu ci-dessus dans la fenêtre de Blender.

**À la main :**

1. *Edit > Preferences > Get Extensions*, menu **Repositories** (en haut à droite), **+**, **Add Remote Repository**.
2. URL : `https://raw.githubusercontent.com/ThomasDM40-dev/rigify-for-ue-releases/main/index.json`
3. Cochez **Check for Updates on Startup**.
4. Cherchez **Rigify For UE** dans *Get Extensions*, puis **Install**.

> [!IMPORTANT]
> Si vous aviez installé l'add-on depuis un fichier `.zip` (*Install from Disk*), désinstallez cette copie
> avant d'installer depuis le dépôt. Sinon Blender garde deux copies et la mise à jour automatique ne
> remplace pas l'ancienne.

## Mises à jour

Depuis la 0.9.29, l'add-on installe lui-même sa nouvelle version au démarrage de Blender (accès réseau activé), puis
propose de redémarrer Blender pour l'utiliser. Pour garder la main, décochez **Update Automatically** dans les
préférences de l'add-on : la mise à jour se fait alors avec le bouton du panneau ou dans *Preferences > Get Extensions*.

## Nouveautés

### 0.9.29

- **Mise à jour automatique** : au démarrage de Blender, l'add-on installe sa nouvelle version et propose de redémarrer.
  Elle fonctionne à partir de cette version, qu'il faut donc encore installer à la main. Seul Rigify For UE est mis à
  jour, plus les autres extensions. Se coupe avec *Update Automatically* dans les préférences de l'add-on.
- **Selected Meshes to Fabric**, patrons plus propres : ils sont remis à plat à leur vraie taille au lieu de suivre les
  UV du jeu, et la capuche est cousue directement à la cape. Le plug-in Marvelous coud aussi les petits segments que
  l'import laissait ouverts et qui faisaient des trous dans les cols et capuches. Renvoyez le mesh pour en profiter.

### 0.9.28

- **Selected Meshes to Fabric** : au retour de Marvelous, le tissu reprend les matériaux et les UV de texture du mesh
  d'origine. Un mesh envoyé avec une version précédente doit être renvoyé. Un autre matériau de tissu posé dessus
  utilise toujours les UV du tissu.
- Le corps et l'armure traversent beaucoup moins le tissu : il est simulé avec des mailles de 10 mm au lieu de 20, et
  son épaisseur va vers l'extérieur. Les fichiers Alembic sont plus lourds.

### 0.9.27

- **Selected Meshes to Fabric** (sous Send to Marvelous) : sélectionnez la cape, le manteau ou la jupe d'un
  personnage, et Marvelous les reçoit en vrai tissu, en place et à leur taille, avec le personnage animé comme
  avatar. Chaque îlot UV devient un patron, cousu aux autres le long des coutures UV (un mesh sans UV est
  refusé). Ensuite, comme d'habitude : *Plugins > Plug-in > Rigify For UE - Dress*, puis Import from Marvelous.
  - Les doublures (faces intérieures des capes et capuches modélisées en double) sont retirées ; *Keep Linings*
    les garde.
  - *Sew Loose Pieces* coud entre elles les pièces d'un même mesh dont les bords se longent à moins de 3 cm.
  - *Hold Hoods Up* fait tenir une capuche en tissu sur la tête : elle reçoit une couture au milieu, des patrons à
    sa vraie taille, et une copie rigide cachée dessous qui suit la tête. Pour qu'elle reste cousue à la cape, les
    deux doivent être dans le même mesh (*Ctrl+J* sinon).
  - Les vêtements non sélectionnés restent rigides sur le personnage.
- Avec plusieurs personnages dans la scène, sélectionner un mesh choisit maintenant le personnage qui le porte.

### 0.9.25

- **Collection « Hair Forces »** (Character Builder > Physics > Forces) : chaque champ de force rangé dans
  cette collection agit sur les cheveux. Wind (rafales, turbulence, ombre de la tête), Force (repousse,
  attire avec une Strength négative), Turbulence (flux de bruit de la taille du champ) et Vortex (tourbillon
  autour de l'axe Z). Strength, Noise, Size, Seed, Falloff et distances Min/Max suivent l'objet et
  s'animent par keyframes. Le « + » ajoute un champ orienté vers le personnage, le X le retire de la
  collection ; Force Response règle la réaction de chaque personnage. Le Wind de la 0.9.24 y est rangé
  automatiquement.
- **Cheveux qui se détachent de la tête** : un bake rejoue les frames de l'animation avec laquelle il a été
  fait. Le panneau mesure maintenant l'écart entre les racines bakées et la tête, affiche une alerte et
  propose « Re-bake » au-delà de 2 cm ; Bake Simulation supprime l'ancien bake avant de rebaker.

### 0.9.24

- **Vent dans les cheveux** (Character Builder > Physics > Wind) : la physique des cheveux est une
  simulation Geometry Nodes, qui ne lit pas les champs de force de Blender ; un objet Wind ne faisait donc
  rien. Choisissez un Wind (ou « + » pour en ajouter un devant le personnage) : sa rotation donne la
  direction, sa Strength et son Noise pilotent le vent et s'animent par keyframes. En plus d'une poussée
  constante : des rafales qui traversent la coiffure dans le sens du vent (Gust Size, Gust Speed), une
  turbulence latérale qui sépare les mèches, et un Wind Shadow où la tête abrite les mèches derrière elle
  (mesh de collision). Strength 100 pousse à peu près comme la gravité, quelle que soit la masse des
  cheveux. Un bake ignore les changements de vent : supprimez-le puis rebakez.

### 0.9.23

- **Hide Skin Under Garments** (section « Garment » du panneau) : Marvelous simule sur un avatar simplifié
  (64 os, 4 influences par point) alors que Blender déforme le personnage complet ; aux hanches, coudes et
  épaules, la peau ressortait par endroits à travers le tissu. Le bouton masque la peau couverte par un
  vêtement sur toute l'animation (30 frames vérifiées), loin des poignets, du col et des ourlets, donc sans
  trou quand une manche se soulève. L'œil à côté du bouton active ou coupe le masque.

### 0.9.22

- **Vêtements Marvelous cassés en pointes** : l'épaisseur ajoutée par la 0.9.21 (option Even Thickness du
  Solidify) envoyait des points à plusieurs mètres sur les petits détails exportés par Marvelous. Option
  retirée ; les fichiers faits avec la 0.9.21 sont réparés à l'ouverture.
- **Vêtements qui traversent le corps dans une autre scène** : l'Alembic se lit en secondes, l'animation du
  personnage en frames ; dans une scène à 24 ou 60 i/s (collection « Cloth » importée dans un autre projet),
  les vêtements prenaient de l'avance ou du retard. Leur temps est maintenant verrouillé sur la cadence
  d'origine, quelle que soit celle de la scène (sans script Python, fonctionne même sans l'addon).

### 0.9.21

- **Tissus propres sur les vêtements Marvelous** : le tissu est posé sur les patrons de Marvelous, à la taille
  réelle du matériau, comme dans Marvelous. Les matériaux BlenderKit glissés sur un vêtement ne sont plus
  minuscules ni coupés par la projection en cube : l'addon remet les UV de patron juste après le dépôt.
- **Section « Garment »** dans le panneau quand un vêtement est sélectionné : matériau ; Fabric (Scale,
  Rotation du droit-fil, Fit Fabric UVs) ; Look (épaisseur en mm, lissage vue / rendu) ; Simulation (Time
  Offset, fichier Alembic).
- **Import from Marvelous** finit chaque vêtement : séparé, tissu posé, Subdivision (1 / 2) et 2 mm
  d'épaisseur. Le tri sweat / pantalon se fait au début de la simulation (il pouvait mal ranger un détail
  touchant l'autre vêtement).

### 0.9.20

- **Separate Garments** (nouveau bouton sous Import from Marvelous, et option de l'import, cochée par défaut) :
  quand Marvelous exporte tous les vêtements en un seul objet Alembic, l'addon en fait un objet par vêtement
  (par exemple sweat et pantalon), toujours animés par l'Alembic. Chaque objet garde son vêtement avec un
  groupe de sommets et un modificateur Mask, sans Geometry Nodes. Les petits morceaux (écusson, passants,
  cordon) vont au vêtement qu'ils touchent.

### 0.9.19

- **Send to Marvelous** : un personnage animé loin de sa pose de repos (par exemple le control rig déplacé
  jusqu'à un décor) glissait jusqu'à sa place pendant la transition, sur 7 m dans le cas signalé, et
  déchirait les vêtements. La pose de repos est maintenant placée là où le personnage se trouve à la première
  frame : il ne se déplace plus que de quelques centimètres. Import from Marvelous ramène toujours le vêtement
  au bon endroit. Les envois faits avec une version précédente se réimportent comme avant.

### 0.9.18

- **Send to Marvelous** : le passage de la pose de repos (où l'on règle les vêtements) à la première pose de
  l'animation dure maintenant 45 images (~1,5 s à 30 i/s) au lieu de 10, et démarre et s'arrête en douceur.
  Les vêtements réglés sur la première frame se déchirent beaucoup moins à l'enregistrement. L'animation
  commence 35 images plus tard dans Marvelous ; Import from Marvelous recale toujours l'Alembic au bon endroit.

### 0.9.17

- **Import d'un personnage (manifest ou DNA)** : il pouvait échouer avec « Existing driver on native output:
  …_face_gui … CTRL_faceGUI … Child Of ». Le moteur visage retire maintenant les anciens drivers et objets de
  pilotage du même personnage avant de les recréer. Les drivers faits à la main bloquent toujours, comme avant.

### 0.9.16

- **Limites d'articulations** : les épaules, les contrôles FK des bras et des jambes, les doigts, la colonne,
  le cou et la tête ne font plus que tourner (position verrouillée). Coudes et genoux ne plient que dans le
  bon sens (5° d'hyperextension au plus), poignets, doigts, épaules et orteils restent dans une amplitude
  humaine, en FK comme en IK. En IK, la jambe et le bras ne peuvent plus tourner sur eux-mêmes au point de
  retourner le genou ou le coude. L'icône **Joint Limits** à côté de *Binding On* les coupe (par exemple pour
  une mocap qui va plus loin) et les ajoute à un rig déjà généré.
- **Tendons de la main** : un shape key par doigt fait ressortir le tendon sur le dos de la main quand le
  doigt se tend ou que le poignet se plie vers l'arrière. Il suit l'animation et part dans l'export comme
  morph target. Il faut un *Regenerate Control Rig* pour l'avoir sur un personnage existant.
- **Contrôles palm** : de fines palettes posées sur le dos de la main, au lieu des grandes ellipses.
- **Écran de chargement à l'import du manifest** : la liste de ce qui s'importe (DNA, matériaux, chaque
  cheveu et vêtement...) s'affiche pendant l'import, au lieu d'une fenêtre blanche.

### 0.9.15

- **Key A-Pose / Key T-Pose sur une frame assise ou accroupie** : tout le corps revient debout dans sa pose
  de repos, là où se trouve le personnage (torse droit à sa hauteur de repos, seule sa place au sol est
  gardée), et les mains, pieds et poles IK suivent. Avant, le torse restait où l'animation le mettait alors
  que les cibles IK revenaient au repos : les bras se levaient et les genoux se pliaient. En T-pose, les bras
  sont bien à l'horizontale.
- **Bouton Restart Blender après une mise à jour** : il enregistre le fichier, redémarre Blender et le
  rouvre sur la même scène.

### 0.9.14

- **Import from Marvelous** : importe l'Alembic exporté de Marvelous directement sur le personnage, à sa
  taille et à sa place (un personnage qui n'a pas une taille humaine est envoyé réduit à Marvelous), avec
  les frames calées sur l'animation de la scène. L'unité de l'export (mm, cm ou m) est détectée toute seule.
- **Key A-Pose / Key T-Pose** : met tout le rig en A-pose ou en T-pose sur la frame courante (bras en FK
  comme en IK). Placez la pose quelques dizaines de frames avant le mouvement pour que Marvelous habille
  le personnage proprement.

### 0.9.13

- **Send to Marvelous, avatar plus propre** : Marvelous reçoit un squelette simple (64 os, 4 influences par
  sommet) au lieu des 1185 os du MetaHuman, et l'export est plus rapide.
- **Animation sans à-coup** : 10 images de transition entre la pose de repos et la première pose de
  l'animation, pour que les vêtements ne s'agitent plus au début. La timeline de Marvelous finit avec
  l'animation.
- **Manches** : leur longueur suit la longueur des bras du personnage, et non plus seulement sa taille.
- **Plus de message « Arrangement Points were not fitted »** inutile pendant l'habillage.

### 0.9.12

- **Regenerate Control Rig** : le `root` revient sous les pieds d'un personnage déplacé (avant, il pouvait
  rester au centre de la scène avec un cercle géant), et un personnage placé en déplaçant son rig de
  contrôle ne revient plus au centre quand on régénère.
- **Send to Marvelous sur tous les PC** : Marvelous est trouvé même installé ailleurs que dans
  Program Files (autre disque, autre édition), le dossier des plug-ins est créé s'il manque, et l'export
  marche même si les préférences de Blender n'ont pas été enregistrées. En cas d'échec, le détail est écrit
  dans `export.log` (le chemin est affiché) : c'est ce fichier qu'il faut envoyer pour demander de l'aide.

### 0.9.11

- **Plusieurs MetaHumans dans la scène** : *Generate Rig* place le contrôle `root` sous les pieds du
  personnage, même s'il n'est pas au centre du monde (avant, il restait à l'origine).
- **Send to Marvelous** : un personnage placé ailleurs dans la scène arrive centré dans Marvelous, pieds au
  sol. Les vêtements suivants se rechargent plus vite, et les tenues lourdes simulent moins longtemps.
- **Message clair si deux add-ons chargent la bibliothèque DNA** (par exemple Rigify For UE et Character
  DNA / Character Assembly) : au lieu de l'erreur `'SwigPyObject' object has no attribute 'read'`, l'add-on
  dit d'en garder un seul et de redémarrer Blender.

### 0.9.10

- **Send to Marvelous** ne fige plus Blender : l'export tourne dans un Blender en arrière-plan, avec un
  bandeau de progression dans la vue 3D (Échap pour annuler) et une fenêtre finale plus lisible.
- **Ajouter des vêtements** : si le personnage est déjà ouvert dans Marvelous, les nouveaux vêtements vont
  par-dessus ceux qu'il porte (option *Add to the Outfit in Marvelous*, décochez pour repartir de zéro).
- **Couches automatiques** : chaque vêtement est mesuré (bas ou haut, ampleur) ; les bas passent sous les
  hauts et le plus ample va dehors (chemise < veste < manteau), quel que soit le nom des fichiers. Une seule
  simulation à la fin, avec moins de pas pour les tenues lourdes.

### 0.9.9

- **Send to Marvelous** envoie le corps nu : les vêtements déjà portés par le personnage (tout mesh
  déformé par le squelette du corps à part la peau) ne partent plus avec l'avatar.
  *Export Character FBX* exporte toujours tout ce qui est visible.

### 0.9.8

- **Send to Marvelous** : un personnage hors taille humaine (moins de 1,2 m ou plus de 2,4 m) est envoyé
  ramené à 1,80 m, sinon Marvelous ne lui pose aucun point d'arrangement. Le facteur s'affiche : appliquez
  l'inverse aux vêtements ramenés dans Blender.
- L'habillage se fait sur l'avatar en pose de repos, puis l'animation est chargée : les vêtements ne sont
  plus drapés en pleine animation.
- Plus de fenêtre d'erreur « Fitting Suit cannot be created ».
- Après l'envoi, Blender affiche les étapes restantes (le clic dans Marvelous).

### 0.9.7

- Export FBX de l'animation corrigé (armatures cachées, slots d'action) ; plage d'images personnalisée et
  détection de la plage de l'action.

### 0.9.6

- **Export Character FBX** : squelette corps + visage, meshes visibles, shape keys du visage animées, en
  centimètres. Option **Hair** (désactivée par défaut) pour ajouter cheveux, barbe, sourcils et cils en tubes.
- **Send to Marvelous** : choisissez des vêtements `.zprj` téléchargés avec leur avatar (par exemple sur
  CLO-SET Connect). Le personnage est exporté sans cheveux, Marvelous Designer s'ouvre, puis un clic sur
  *Plugins > Plug-in > Rigify For UE - Dress* fait le reste : avatar en cm avec ses points d'arrangement et
  son animation, chaque vêtement posé (bas puis hauts) et mis à la taille du personnage, puis simulé.
- Le plug-in Marvelous (`rfue_auto_arrange.py`) est aussi disponible seul dans la release.
- Windows uniquement pour Send to Marvelous. Testé sur Marvelous Designer 2026.0 avec un jean et un sweat de
  Connect. Jupes, robes, chaussures et chapeaux ne sont pas encore gérés.

### 0.9.5

- **Pipette d'animation** : sous *Import Body FK Animation*, choisissez à la pipette une armature Mixamo ou
  UE animée déjà dans la scène, puis **Retarget**. L'armature source n'est pas modifiée.
- **Vêtements** : plus de déchirure en dents de scie à l'entrejambe quand une jambe tourne fort. Les poids
  du vêtement sont adoucis sur les hanches et les jambes (assemblage et *Fit Clothes*).

### 0.9.4

- **Import Mixamo** : *Import Body FK Animation* accepte les FBX Mixamo (`mixamorig:` ou `mixamorig_`).
  L'animation est mise à l'échelle sur la hauteur du bassin et la T-pose Mixamo est recalée sur la pose
  de repos du personnage, membre par membre (doigts compris). Le déplacement du bassin est conservé.
- **Transfer** (en bas du panneau) : *Copy* / *Paste* d'un personnage complet vers une autre scène ou un
  autre fichier `.blend`, et *Send to Scene* en un clic. Squelettes, control rig, face board, cheveux,
  vêtements, animation, rig instance Face Engine et réglages Character Builder suivent. Les textures et
  fichiers DNA restent liés par chemin absolu : ne déplacez pas le dossier du personnage.

### 0.9.3

- **Character Builder** : l'intérieur des vêtements (doublure du col, intérieur des ourlets) est transparent.
  Là où la peau ne touche pas tout à fait le col, on voit la peau au lieu de la doublure.

### 0.9.2

- **Character Builder** : plus de trous noirs au col (et aux ourlets) des vêtements. L'AO baked pour UE
  rendait l'intérieur du vêtement noir absolu, visible là où le cou est un peu plus creux que le corps
  d'origine du vêtement. L'intérieur est maintenant ombré comme du tissu. S'applique à chaque assemblage.

### 0.9.1

- **Mise à jour intégrée** : l'onglet *Rigify UE* vérifie automatiquement les nouvelles versions sur GitHub au démarrage (si l'accès réseau est activé) et propose un bouton de mise à jour directement dans le panneau, que l'add-on ait été installé depuis le dépôt ou depuis un fichier `.zip`.

### 0.9.0

- **IK Stretch** : le curseur *IK Stretch* des bras et des jambes fonctionne. Le squelette UE et le mesh suivent
  le bras étiré (volume conservé comme Rigify), la main et le pied restent sous leur contrôle. Les rigs déjà
  générés sont mis à jour à l'ouverture du fichier.
- Bake : plus de décalage des doigts sur une animation étirée.
- Les modules intégrés deviennent **Character Builder** et **Face Engine**.
- Aucune fenêtre de collecte de données : l'add-on n'envoie rien.

## Configuration requise

- Blender 4.2 ou plus récent pour le control rig et l'animation.
- Blender 4.5+ pour Face Engine, Blender 5.2+ pour Character Builder.
- Windows pour l'évaluation RigLogic et l'import Alembic avancé (bibliothèques natives fournies pour Windows).

## Licences et crédits

Rigify For UE est distribué sous **GPL-3.0-or-later**.

- **Character Builder** est une version modifiée et renommée de *Character Assembly* de Poly Hammer
  (LGPL-3.0-or-later). **Face Engine** est une version modifiée et renommée de *Character DNA* de Poly Hammer
  (GPL-3.0). Les modifications sont listées dans les fichiers `NOTICE.md` de chaque module. Le module natif
  propriétaire de Character DNA n'est pas inclus : le convertisseur de mesh n'est donc pas disponible.
- Bindings DNA et RigLogic : OpenRigLogic, Epic Games, Inc. (MIT).
- Roues Python : PyAlembic (BSD-3-Clause), pyufbx (MIT).

Rigify For UE n'est ni affilié à Poly Hammer, ni à Epic Games.

## Publier une nouvelle version (mainteneur)

1. Augmentez `version` dans `blender_manifest.toml` de l'add-on.
2. `python publish.py "chemin/vers/rigify_for_ue" --notes "Ce qui change"`

Le script construit le zip avec Blender, régénère `index.json`, crée la release GitHub et pousse l'index :
les utilisateurs reçoivent la mise à jour au prochain démarrage de Blender.
