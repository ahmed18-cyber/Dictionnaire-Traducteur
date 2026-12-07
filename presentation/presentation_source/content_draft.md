# Plan de Présentation - Dictionnaire & Traducteur

## 01 — PAGE DE GARDE
- **Titre :** Dictionnaire & Traducteur
- **Sous-titre :** Application Web Multilingue avec Expérience 3D Interactive
- **Institution :** Université Abdelmalek Essaâdi | École Supérieure de Technologie de Tétouan
- **Filière :** Intelligence Artificielle (S3)
- **Cours :** Techniques du Web et Architectures Distribuées
- **Étudiants :** [Nom de l'étudiant]
- **Professeur :** [Nom du professeur]
- **Année Universitaire :** 2026-2027

## 02 — PLAN DE PRÉSENTATION
1. Contexte et Problématique
2. Objectifs du Projet
3. Fonctionnalités Principales
4. Architecture du Système
5. Technologies Utilisées
6. Expérience Utilisateur & Design
7. Zoom sur le Module Dictionnaire
8. Zoom sur le Module Traducteur
9. Persistance et Historique
10. Fonctionnement Technique (Flux)
11. Tests et Résultats
12. Conclusion et Perspectives

## 03 — CONTEXTE ET PROBLÉMATIQUE
- **Besoin :** Accès rapide à des définitions précises et des traductions fiables dans un environnement académique et professionnel.
- **Problématique :** La fragmentation des outils (un site pour le dico, un autre pour la trad) et le manque d'interfaces modernes et immersives.
- **Motivation :** Créer une solution unifiée, performante et esthétiquement plaisante ("Porcelain Design").

## 04 — OBJECTIFS DU PROJET
- **Unification :** Regrouper dictionnaire lexicographique et traducteur automatique.
- **Multi-langues :** Support complet du Français, Anglais, Arabe (RTL) et Espagnol.
- **Performance :** Backend rapide sous FastAPI et Frontend réactif avec Vite.
- **Innovation :** Intégration d'une interface 3D interactive pour la navigation linguistique.

## 05 — FONCTIONNALITÉS PRINCIPALES
- **Dictionnaire :** Définitions, phonétique, exemples, synonymes, antonymes.
- **Traducteur :** Jusqu'à 5000 caractères, détection automatique, inversion des langues.
- **Support RTL :** Interface adaptée dynamiquement pour l'Arabe.
- **Sauvegarde :** Historique et favoris accessibles hors ligne (localStorage).

## 06 — ARCHITECTURE GÉNÉRALE
- **Modèle :** Client-Serveur (Découplage total).
- **Frontend :** SPA (Single Page Application) communiquant via REST API.
- **Backend :** API Gateway/Wrapper assurant la sécurité (gestion des clés API) et la normalisation des données.
- **Services Externes :** LibreTranslate (Traduction) & FreeDictionaryAPI (Lexicographie).

## 07 — TECHNOLOGIES UTILISÉES
- **Frontend :** React, TypeScript, Vite, Tailwind CSS.
- **3D :** Three.js, @react-three/fiber.
- **Backend :** Python, FastAPI, Httpx (Async client).
- **Déploiement/Dev :** Uvicorn, Pip, Node.js.

## 08 — INTERFACE ET EXPÉRIENCE UTILISATEUR
- **Design :** Identité "Porcelain & Graphite" (Épuré, académique, élégant).
- **Navigation :** Barre latérale responsive.
- **Astrolabe 3D :** Sculpture linguistique interactive en page d'accueil pour une immersion immédiate.
- **Accessibilité :** Support du mode "Reduced Motion" et fallbacks WebGL.

## 09 — MODULE DICTIONNAIRE
- **Workflow :** Saisie -> Validation Backend -> Requête FreeDictionaryAPI -> Normalisation -> Affichage.
- **Détails :** Gestion des catégories grammaticales, prononciations audio/IPA, et attributions Wiktionary.
- **Extension :** Boutons "Afficher tout" pour les définitions et exemples longs.

## 10 — MODULE TRADUCTEUR
- **Moteur :** LibreTranslate (basé sur Argos Translate).
- **Fonctions :** Détection de langue (Confidence score), traduction par paires vérifiées dynamiquement.
- **UI :** Zones de texte avec indicateur de caractères et support RTL natif.

## 11 — HISTORIQUE ET FAVORIS
- **Concept :** Persistance côté client pour la confidentialité et la rapidité.
- **Techno :** localStorage API.
- **Usage :** Retrouver ses dernières recherches et marquer des termes importants d'un clic (étoile).

## 12 — FONCTIONNEMENT TECHNIQUE
- **Flux d'une requête :**
  1. Action utilisateur (ex: Traduire).
  2. Appel async service (apiClient).
  3. Route FastAPI (Validation + Client HTTP).
  4. Réponse JSON structurée.
  5. Mise à jour de l'état (React State) et affichage.

## 13 — TESTS, RÉSULTATS ET LIMITES
- **Tests :** Pytest pour le backend (validation des routes et clients).
- **Qualité :** Linting (ESLint) et vérification de types (TypeScript) côté frontend.
- **Limites :** Dépendance aux APIs tierces, limite de 5000 caractères pour la traduction.

## 14 — CONCLUSION ET PERSPECTIVES
- **Bilan :** Application complète, robuste et au design soigné.
- **Compétences :** Maîtrise de l'architecture distribuée, FastAPI, et intégration 3D.
- **Perspectives :** Ajout de la synthèse vocale (TTS), support de plus de langues, et base de données SQL pour la synchronisation multi-appareils.
- **MERCI POUR VOTRE ATTENTION.**
