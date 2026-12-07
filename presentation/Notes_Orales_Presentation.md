# Notes Orales - Présentation Dictionnaire & Traducteur

## 01 — PAGE DE GARDE
Bonjour à tous. Je vais vous présenter mon projet de fin de module pour le cours de Techniques du Web et Architectures Distribuées. Mon projet s'intitule "Dictionnaire & Traducteur", une application web moderne qui allie lexicographie, traduction et une expérience visuelle immersive en 3D.

## 02 — PLAN DE PRÉSENTATION
Notre présentation suivra ce plan : nous commencerons par le contexte et les objectifs, puis nous explorerons l'architecture technique et les technologies utilisées. Nous ferons ensuite un focus sur les modules de dictionnaire et de traduction, avant de terminer par les résultats des tests et les perspectives d'évolution.

## 03 — CONTEXTE ET PROBLÉMATIQUE
Dans un monde de plus en plus connecté, l'accès rapide à l'information linguistique est crucial. Souvent, les utilisateurs doivent jongler entre plusieurs outils peu ergonomiques. L'idée était de créer une plateforme unique qui ne se contente pas de traduire, mais qui offre une véritable exploration du sens des mots avec une interface élégante.

## 04 — OBJECTIFS DU PROJET
Les objectifs étaient clairs : unifier deux services majeurs, supporter quatre langues clés dont l'arabe avec sa spécificité de lecture de droite à gauche, et garantir des performances optimales grâce à des technologies de pointe. L'innovation majeure réside dans l'usage de la 3D pour la navigation.

## 05 — FONCTIONNALITÉS PRINCIPALES
L'application propose un dictionnaire complet avec phonétique et exemples, un traducteur puissant capable de détecter automatiquement la langue source, et une gestion intelligente de l'historique et des favoris stockés localement pour une rapidité maximale.

## 06 — ARCHITECTURE GÉNÉRALE
Techniquement, nous avons opté pour un découplage total. Le Frontend React est une application monopage qui interagit avec un Backend FastAPI. Ce dernier joue le rôle de passerelle sécurisée vers les APIs externes de dictionnaire et de traduction, garantissant une séparation nette des responsabilités.

## 07 — TECHNOLOGIES UTILISÉES
Côté pile technologique, nous utilisons React avec Vite pour la rapidité du développement frontend. La 3D est propulsée par Three.js. Le backend repose sur Python et FastAPI, choisi pour sa rapidité et son support natif de l'asynchronisme avec la bibliothèque Httpx.

## 08 — INTERFACE ET EXPÉRIENCE UTILISATEUR
Le design "Porcelain" privilégie la clarté et l'élégance. L'élément central est l'astrolabe 3D sur la page d'accueil, qui permet de choisir sa langue de manière interactive. L'interface est totalement responsive et s'adapte parfaitement aux mobiles.

## 09 — MODULE DICTIONNAIRE
Le dictionnaire extrait des données riches : définitions multiples, prononciations phonétiques et exemples d'utilisation. Chaque recherche est normalisée par le backend pour offrir une structure de données constante au frontend, peu importe la langue source.

## 10 — MODULE TRADUCTEUR
Pour la traduction, nous intégrons LibreTranslate. L'application permet de traduire jusqu'à 5000 caractères. Une attention particulière a été portée à l'arabe, avec un basculement dynamique de l'interface en mode RTL (Right-to-Left) pour une lecture naturelle.

## 11 — HISTORIQUE ET FAVORIS
Pour éviter les requêtes inutiles et améliorer l'expérience utilisateur, nous utilisons le LocalStorage du navigateur. Cela permet de retrouver instantanément ses recherches passées et ses mots favoris, même après avoir fermé l'onglet, sans avoir besoin d'une base de données complexe.

## 12 — FONCTIONNEMENT TECHNIQUE
Voici le flux typique : l'utilisateur lance une action, le frontend envoie une requête asynchrone à notre API FastAPI. Le backend valide la demande, interroge le service tiers, transforme la réponse brute en un format optimisé et la renvoie au client pour affichage immédiat.

## 13 — TESTS, RÉSULTATS ET LIMITES
Le projet a été validé par des tests unitaires backend avec Pytest. Le code frontend est rigoureusement typé avec TypeScript pour minimiser les erreurs. Les limites actuelles incluent la dépendance aux serveurs tiers et le plafond de caractères pour la traduction gratuite.

## 14 — CONCLUSION ET PERSPECTIVES
En conclusion, ce projet m'a permis de consolider mes acquis en architectures distribuées et en développement web moderne. Les prochaines étapes seraient l'intégration de la synthèse vocale pour écouter les définitions et le passage à une base de données persistante pour la synchronisation.
Merci de votre attention, je suis maintenant ouvert à vos questions.
