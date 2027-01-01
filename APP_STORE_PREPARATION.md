# KADER AI — préparation iOS et App Store

## État actuel

KADER AI est actuellement une application web FastAPI hébergée sur Render. L'interface peut être ouverte dans Safari et ajoutée à l'écran d'accueil comme raccourci web.

Les routes actuellement prévues sont :
- `/` : interface d'analyse sportive
- `/api/status` : état du service
- `/api/analyze` : rapport méthodologique à partir des informations saisies

À ce stade, le moteur IA et les flux de données sportives en direct ne sont pas connectés. Les rapports ne doivent donc pas être présentés comme des prédictions fiables ni comme des données en direct.

## Préparation déjà ajoutée

- Manifeste web `/manifest.webmanifest`
- Icône web vectorielle `/icon.svg`
- Enregistrement d'un service worker pour la mise en cache de l'interface

## Travail nécessaire avant une soumission Apple

1. Tester le site sur plusieurs tailles d'écran et corriger les éventuels problèmes.
2. Développer une vraie valeur fonctionnelle : sources sportives autorisées, données datées et vérifiables, explication des limites et moteur d'analyse réellement configuré.
3. Ajouter une page d'assistance avec un moyen de contact valide.
4. Rédiger une politique de confidentialité qui décrit exactement les données collectées, leur usage, leur conservation et les services tiers. Ne pas publier une politique générique inexacte.
5. Préparer les captures d'écran iPhone, le nom, la description, la catégorie, l'âge cible et les informations de confidentialité App Store Connect.
6. Créer et tester le projet iOS, le signer et l'archiver avec Xcode sur un Mac ou un service de compilation cloud compatible.
7. Faire vérifier le compte développeur et la soumission par un parent ou adulte responsable si nécessaire.
8. Soumettre à Apple et traiter les éventuels retours de revue.

## Limite importante

Un simple affichage du site dans une WebView peut être refusé par Apple s'il n'apporte pas une expérience d'application suffisamment utile. L'ajout à l'écran d'accueil n'est pas une publication App Store. Aucun compte, certificat, mot de passe ou code de vérification ne doit être partagé dans le dépôt ou dans une conversation.
