# AeroOnto — Ontologie du domaine aéroportuaire

Projet du module **Ontologies et Web Sémantique** (Master 2 SII).
Auteures : BOUSSAD Manal, MEZIANI Melissa — Encadrante : Mme AIT YAKOUB.

## Problématique

Dans un aéroport, les informations sont nombreuses, dispersées et liées entre elles : vols (horaires, statut, porte,
avion), lieux (aéroports, terminaux, portes, villes, pays), personnes (passagers, pilotes, hôtesses/stewards, agents
d'enregistrement) et objets (billets, bagages). Elles sont souvent gérées par des systèmes séparés. Cela empêche
d'avoir une vue d'ensemble, laisse passer des erreurs (deux vols à la même porte au même horaire) et isole les données
des connaissances disponibles sur le Web.

## Objectif

AeroOnto représente formellement les connaissances du domaine aéroportuaire dans un modèle commun (OWL 2, 22 classes)
afin de :

- **modéliser** tout le domaine : vols, aéroports, terminaux, portes d'embarquement, compagnies aériennes, avions,
  passagers, billets, bagages, employés, villes et pays ;
- **interroger** les données avec SPARQL pour répondre aux besoins concrets de l'aéroport ;
- **raisonner** automatiquement (HermiT, SWRL) : classement des passagers et des vols, détection des conflits ;
- **interopérer** avec le Web sémantique : alignement avec DBpedia, schema.org et Wikidata pour vérifier
  et compléter les données.

## Fichiers

| Fichier | Contenu |
|---|---|
| [aeroonto.owl](aeroonto.owl) | Ontologie (OWL 2, syntaxe RDF/XML) |
| [aeroonto_infere.owl](aeroonto_infere.owl) | Ontologie avec les inférences du raisonneur HermiT |
| [aeroonto-liens.owl](aeroonto-liens.owl) | Liens `owl:sameAs` vers DBpedia et Wikidata |
| [requetes-finales.sparql](requetes-finales.sparql) | Les 7 requêtes SPARQL finales (5 fédérées + 2 locales), chacune précédée de son objectif |
| [aeroonto-config.ttl](aeroonto-config.ttl) | Configuration Fuseki (dataset `aeroonto`, mot-clé `SERVICE` autorisé) |
| [app_test.py](app_test.py) | Application de test (Python + SPARQLWrapper) |

## Identifiant

- IRI : `https://manalboussad.github.io/aeroonto/aeroonto`
- Préfixe : `aero:` = `https://manalboussad.github.io/aeroonto/aeroonto#`

## Utilisation

- Ouvrir `aeroonto.owl` dans Protégé (raisonneur HermiT).
- Lancer Fuseki depuis le dossier du dépôt (Java 21, [Apache Jena Fuseki](https://jena.apache.org/download/)) :

      java -jar <chemin>/fuseki-server.jar --config aeroonto-config.ttl

  puis ouvrir `http://localhost:3030` → `aeroonto` → `query` (ou interroger `http://localhost:3030/aeroonto/sparql`).
- Coller **une** requête de [requetes-finales.sparql](requetes-finales.sparql) avec ses lignes `PREFIX`, puis l'exécuter.
- Lancer l'application : `pip install SPARQLWrapper rdflib` puis `python app_test.py`.

## Alignement avec les autres ontologies

| Niveau | Lien | Exemples |
|---|---|---|
| Individus | `owl:sameAs` | `aero:ALG` = `dbr:Houari_Boumediene_Airport` = `wd:Q623452` |
| Classes | `owl:equivalentClass` | `Aeroport` ≡ `dbo:Airport` ≡ `schema:Airport` ; `CompagnieAerienne` ≡ `dbo:Airline` ≡ `schema:Airline` ; `Ville` ≡ `dbo:City` ; `Pays` ≡ `dbo:Country` ; `Personne` ≡ `dbo:Person` ; `Vol` ≡ `schema:Flight` |
| Sous-classes (inférées) | `rdfs:subClassOf` | HermiT déduit `Passager` ⊑ `dbo:Person` et `Pilote` ⊑ `dbo:Person` (via `Personne` ≡ `dbo:Person`) |

Grâce à la transitivité de l'équivalence, HermiT déduit aussi `dbo:Airline` ≡ `schema:Airline` :
DBpedia et schema.org se retrouvent alignés à travers AeroOnto.

## Requêtes SPARQL

Le fichier [requetes-finales.sparql](requetes-finales.sparql) contient 7 requêtes.

### Requêtes fédérées : notre ontologie et Wikidata côte à côte (1 à 5)

Le mot-clé `SERVICE` envoie une partie de la requête à Wikidata ; Fuseki fusionne la réponse avec nos données.
Chaque requête affiche côte à côte une information de notre ontologie (colonnes `_nous`) et la même information
dans Wikidata (colonnes `_wikidata`). Les classes sont écrites avec le vocabulaire de DBpedia / schema.org
(`?a a dbo:Airport`, `?v a schema:Flight`…) : elles trouvent nos individus grâce aux `owl:equivalentClass`
et à l'inférence de HermiT.

| Requête | Classe alignée | Objectif | Informations communes |
|---|---|---|---|
| 1. Aéroports | `Aeroport` ≡ `dbo:Airport` | Vérifier que chaque aéroport correspond au même aéroport dans Wikidata (liens `owl:sameAs` corrects) | nom, code IATA, code OACI, ville, pays |
| 2. Villes | `Ville` ≡ `dbo:City` | Vérifier nos villes et voir les aéroports qui les desservent (un seul chez nous, tous dans Wikidata) | nom, pays, aéroport(s) |
| 3. Vols | `Vol` ≡ `schema:Flight` | Vérifier ce qui est relié à chaque vol (Wikidata ne contient pas nos vols) | aéroports de départ et d'arrivée, pays, compagnie |
| 4. Employés | `Personne` ≡ `dbo:Person` | Vérifier la nationalité de chaque employé, sa compagnie et le pays de celle-ci | nationalité, compagnie, pays de la compagnie |
| 5. Passagers | `Personne` ≡ `dbo:Person` | Vérifier la nationalité et la destination de chaque passager | nationalité, ville, pays et aéroport de destination |

Exemple (requête 1) : `ALG` — `DAAG` — Alger — Algérie, identique dans notre ontologie et dans Wikidata.

### Requêtes locales : notre ontologie seule (6 et 7)

| Requête | Objectif | Exemple de résultat |
|---|---|---|
| 6. Bagage perdu | À partir d'un numéro d'étiquette, retrouver le propriétaire (passeport, nationalité), son billet et sa classe, son vol (compagnie, départ, destination, heure, porte, terminal, statut) et l'agent qui a enregistré le bagage | `AH-457812` → Manal Boussad, vol AH1006 ALG → CDG, porte B2, Terminal 2, retardé, enregistré par Karim Cherif |
| 7. Vols retardés | Pour chaque vol retardé : nouvelle heure de départ (heure prévue + retard), porte, terminal, avion et personnes à prévenir (pilotes, passagers, bagages) | AH1006 : prévu à 10:30, retard de 40 min → 11:10 ; pilotes Lina Saidi et Rachid Mebarki ; passagère Manal Boussad |

### Limites observées

- Wikidata ne contient ni nos vols ni nos personnes : pour ces classes, on compare les entités qui leur sont reliées
  (aéroports, pays, compagnies) grâce aux liens `owl:sameAs`.
- Les données externes peuvent être plus larges ou différentes des nôtres (ex. Wikidata liste plusieurs aéroports par ville).
- Wikidata limite parfois le nombre de requêtes (erreur 429) et DBpedia peut être indisponible (erreur 502) :
  relancer la requête après une minute.
