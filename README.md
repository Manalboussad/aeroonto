# AeroOnto — Ontologie du domaine aéroportuaire

Projet du module **Ontologies et Web Sémantique** (Master 2 SII).
Auteures : BOUSSAD Manal, MEZIANI Melissa — Encadrante : Mme AIT YAKOUB.

AeroOnto représente formellement les connaissances du domaine aéroportuaire (vols, aéroports, terminaux,
portes d'embarquement, compagnies aériennes, avions, passagers, billets, bagages, employés, villes et pays)
afin de permettre l'interrogation, le raisonnement et le partage interopérable de ces données sur le Web sémantique.

## Fichiers

| Fichier | Contenu |
|---|---|
| [aeroonto.owl](aeroonto.owl) | Ontologie (OWL 2, syntaxe RDF/XML) |
| [aeroonto_infere.owl](aeroonto_infere.owl) | Ontologie avec les inférences du raisonneur HermiT |
| [aeroonto-liens.owl](aeroonto-liens.owl) | Liens owl:sameAs vers DBpedia et Wikidata |
| [requetes.sparql](requetes.sparql) | Requêtes SPARQL Q1 à Q10 |
| [app_test.py](app_test.py) | Application de test (Python + SPARQLWrapper) |

## Identifiant

- IRI : `https://manalboussad.github.io/aeroonto/aeroonto`
- Préfixe : `aero:` = `https://manalboussad.github.io/aeroonto/aeroonto#`

## Utilisation

- Ouvrir `aeroonto.owl` dans Protégé (raisonneur HermiT).
- Charger `aeroonto_infere.owl` et `aeroonto-liens.owl` dans un dataset Apache Jena Fuseki nommé `aeroonto`,
  puis interroger `http://localhost:3030/aeroonto/sparql`.
- Lancer l'application : `pip install SPARQLWrapper rdflib` puis `python app_test.py`.
