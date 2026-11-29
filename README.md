# resume : génération de cv via templates

## Pourquoi ce dépôt ?

J'ai pour habitude depuis quelques années de faire mon cv en html pur dans ce dépôt. 

Cette méthode permet de créer des documents propres où tout est homogène et bien aligné, mais cela a le défaut de mêler le contenu 
et le layout dans le même fichier, ce qui rend difficile la modification de l'un ou de l'autre indépendemment.

Je me suis donc donné le défi le temps d'une soirée d'écrire, sans assistance par IA pour l'exercice, de développer un petit script 
qui me permetterait de transformer une configuration JSON en un CV d'après un template HTML.

En bonus, ce README également généré via templating contient les mêmes informations que mon CV.

## Utilisation

La dernière version de chromium est nécéssaire pour le rendu du pdf.

Pour lancer le script, installer les dépendances :

```sh
pip install -r requirements.txt
```

Puis, exécuter le rendu du CV des informations au format JSON via:

```sh
python resume.py render resume.json
```

Pour consulter le schéma du json attendu par la commande render :

```sh
python resume.py schema
```


# Léopold Favre

Développeur full-stack basé à Orléans, plus de quatre ans d&#39;expérience. Technologies de prédilection : Python, Java, React et Kubernetes, avec un intérêt marqué pour l&#39;intégration continue et la culture DevOps.
Passionné par la qualité de code et les architectures élégantes, j&#39;aspire à transmettre cette exigence d&#39;ici quelques années en tant que Tech Lead ou manager d&#39;une équipe de développement.

## Compétences

- Architecture logicielle et applicative, micro-services
- Mentorat et revue de code
- Gestion de projet agile (Scrum, Kanban), rôle de Scrum Master
- Qualité : tests unitaires, fonctionnels et end-to-end
- Sécurité des systèmes d&#39;information, RGPD
- Développement assisté par IA, mise en place de skills

## Expériences


### Axereal

####  Juillet 2025 - Aujourd&#39;hui

- Développement du back-end du portail web des agriculteurs.
- Référend technique sur le démarrage d&#39;une application de suivi des transports de production agricole.
- Déploiement du Design System dans les applications internes, avec la Product Designeuse.
- Bibliothèque Python interne de standardisation des pratiques, adoptée dans 2 projets à ce jour.
- Stack :
    - Back-end : Java, Python, Spring Boot, PostgreSQL
    - Front-end : TypeScript, React, Material UI
    - Cloud : Azure (Functions, Service Bus, Entra ID), Kubernetes, Helm, Rancher
    - Observabilité : ELK
    - IA : Claude Code, GitHub Copilot 

### INSEE

####  Juillet 2024 - Juillet 2025

- Développement et maintenance du référentiel géographique des logements.
- &gt; 3 000 utilisateurs : grandes communes et gestionnaires INSEE.
- Lead Dev et Scrum Master par intérim.
- Migration de Java 11 / JEE vers Java 21 / Spring Boot.
- Suivi d&#39;audits de sécurité et mise en conformité.
- Stack :
    - Back-end : Java, JEE, Spring Boot, Hibernate, PostgreSQL/PostGIS, Elasticsearch
    - Front-end : TypeScript, React, Redux, Material UI, OpenLayers
    - CI/CD : GitLab CI

### Meteo*Swift / Trailstone

####  Février 2022 - Mars 2024

- Système de prévision de production des parcs éoliens et solaires (&gt; 1 GW).
- ETL des prévisions météorologiques (&gt; 10 fournisseurs, &gt; 100 Go par jour).
- Mise en production des modèles de machine learning.
- Développement d&#39;une application web de gestion.
- Migration de l&#39;infrastructure AWS suite au rachat de l&#39;entreprise sans downtime
- Création d&#39;une solution de suivi des chemins de données de bout-en-bout d&#39;après les logs des microservices
- Stack :
    - Back-end : Python, Django, Pandas, MySQL
    - Cloud : AWS (S3, SQS, RDS, EKS, Lambda), Terraform, Kubernetes, Helm, ArgoCD
    - CI/CD : Bitbucket Pipelines
    - Observabilité : Grafana, Loki, Prometheus, CloudWatch

## Formation
 

### Grenoble INP - ENSIMAG

#### Septembre 2019 - Juillet 2022
     
- École d&#39;ingénieurs en informatique, filière « Ingénierie des systèmes d&#39;information »
- Projet Génie Logiciel : compilateur d&#39;un langage orienté objet, en équipe de cinq, à partir d&#39;un cahier des charges et de tests end-to-end imposés


### Lycée Fénelon (Paris)

#### Septembre 2017 - Juillet 2019
     
- Classes préparatoires MPSI puis MP*
- Admission à l&#39;ENSIMAG via le Concours Commun INP, admissibilité au Concours Commun Mines-Pont


## Autres

### Centres d&#39;intérêt

- Anglais professionnel (TOEIC B2), deux ans en environnement anglophone
- Français : langue maternelle
### Centres d&#39;intérêt

- Musculation et course à pied
- Logiciels libres
