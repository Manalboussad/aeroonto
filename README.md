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
| [requetes.sparql](requetes.sparql) | Requêtes SPARQL Q1 à Q10 (données locales) |
| [requetes-federees.sparql](requetes-federees.sparql) | Requêtes fédérées R1 à R8 (comparaison avec DBpedia et Wikidata) |
| [aeroonto-config.ttl](aeroonto-config.ttl) | Configuration Fuseki (dataset `aeroonto`, mot-clé `SERVICE` autorisé) |
| [app_test.py](app_test.py) | Application de test (Python + SPARQLWrapper) |

## Identifiant

- IRI : `https://manalboussad.github.io/aeroonto/aeroonto`
- Préfixe : `aero:` = `https://manalboussad.github.io/aeroonto/aeroonto#`

## Utilisation

- Ouvrir `aeroonto.owl` dans Protégé (raisonneur HermiT).
- Lancer Fuseki depuis le dossier du dépôt (Java 21, [Apache Jena Fuseki](https://jena.apache.org/download/)) :

      java -jar <chemin>/fuseki-server.jar --config aeroonto-config.ttl

  puis interroger `http://localhost:3030/aeroonto/sparql` ou l'interface `http://localhost:3030`.
- Lancer l'application : `pip install SPARQLWrapper rdflib` puis `python app_test.py`.

## Alignement avec les autres ontologies

| Niveau | Lien | Exemples |
|---|---|---|
| Individus | `owl:sameAs` | `aero:ALG` = `dbr:Houari_Boumediene_Airport` = `wd:Q623452` |
| Classes | `owl:equivalentClass` | `Aeroport` ≡ `dbo:Airport` ≡ `schema:Airport` ; `CompagnieAerienne` ≡ `dbo:Airline` ≡ `schema:Airline` ; `Ville` ≡ `dbo:City` ; `Pays` ≡ `dbo:Country` ; `Personne` ≡ `dbo:Person` ; `Vol` ≡ `schema:Flight` |
| Sous-classes (inférées) | `rdfs:subClassOf` | HermiT déduit `Passager` ⊑ `dbo:Person` et `Pilote` ⊑ `dbo:Person` (via `Personne` ≡ `dbo:Person`) |

Grâce à la transitivité de l'équivalence, HermiT déduit aussi `dbo:Airline` ≡ `schema:Airline` :
DBpedia et schema.org se retrouvent alignés à travers AeroOnto.

## Requêtes fédérées (comparaison avec DBpedia et Wikidata)

Le mot-clé `SERVICE` envoie une partie de la requête à DBpedia ou Wikidata ; Fuseki fusionne les réponses
avec nos données. Chaque requête de [requetes-federees.sparql](requetes-federees.sparql) répond à un besoin d'aéroport :

| Requête | Objectif | Sources |
|---|---|---|
| R1 | Bilan de l'alignement : nombre d'instances de chaque classe équivalente chez nous et dans DBpedia | AeroOnto + DBpedia |
| R2 | Fiche comparative des aéroports : code OACI identique dans les 3 sources (liens validés), altitude, trafic annuel | AeroOnto + DBpedia + Wikidata |
| R3 | Aéroports de dégagement dans la ville de destination de chaque vol | AeroOnto + DBpedia |
| R4 | Aéroports algériens pas encore desservis par notre réseau | AeroOnto + DBpedia |
| R5 | Compagnies ayant Alger comme hub et n'opérant pas encore nos vols | AeroOnto + Wikidata |
| R6 | Compagnies algériennes partenaires potentielles | AeroOnto + DBpedia |
| R7 | Potentiel des destinations : nombre de vols / population de la ville | AeroOnto + DBpedia |
| R8 | Informations voyageurs : monnaie et langues officielles du pays d'arrivée | AeroOnto + DBpedia |

### Limites observées
- Les données externes peuvent être incomplètes ou incohérentes : pas de langue officielle pour la France
  dans DBpedia, « Franc Pacifique » parmi les monnaies françaises, capitale de l'Algérie mal renseignée.
- DBpedia ne rattache pas tous les aéroports à leur ville (Orly n'apparaît pas pour Paris).
- Wikidata limite parfois le nombre de requêtes : relancer la requête après une minute.
