"""Application de test d'AeroOnto : tableau de bord des vols.

Interroge l'endpoint SPARQL Fuseki (http://localhost:3030/aeroonto/sparql).
Si Fuseki n'est pas lancé, l'application interroge directement le fichier
aeroonto_infere.owl avec rdflib (mêmes requêtes SPARQL).
Les destinations sont enrichies avec Wikidata grâce aux liens owl:sameAs.

Installation : pip install SPARQLWrapper rdflib
"""
import json, os, urllib.request, urllib.parse

ENDPOINT = "http://localhost:3030/aeroonto/sparql"
HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = """PREFIX aero: <https://manalboussad.github.io/aeroonto/aeroonto#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
"""

def requete(q):
    """Exécute une requête SELECT et renvoie une liste de dictionnaires."""
    try:
        from SPARQLWrapper import SPARQLWrapper, JSON
        s = SPARQLWrapper(ENDPOINT); s.setQuery(PREFIX + q); s.setReturnFormat(JSON); s.setTimeout(3)
        res = s.query().convert()["results"]["bindings"]
        return [{k: v["value"] for k, v in r.items()} for r in res]
    except Exception:
        from rdflib import Graph
        if not hasattr(requete, "graphe"):
            requete.graphe = Graph()
            requete.graphe.parse(os.path.join(HERE, "aeroonto_infere.owl"))
            requete.graphe.parse(os.path.join(HERE, "aeroonto-liens.owl"))
            print("(Fuseki indisponible : requêtes exécutées sur aeroonto_infere.owl)\n")
        return [{str(k): str(v) for k, v in r.asdict().items()} for r in requete.graphe.query(PREFIX + q)]

def nom(uri): return uri.split("#")[-1]

vols = requete("""
SELECT ?vol ?numero ?dep ?arr ?porte ?statut ?type WHERE {
  ?vol a aero:Vol ; aero:numeroVol ?numero ; aero:aeroportDepart/aero:codeIATA ?dep ;
       aero:aeroportArrivee/aero:codeIATA ?arr ; aero:porteAttribuee/aero:numeroPorte ?porte ;
       aero:aPourStatut ?statut .
  ?vol a ?type . FILTER(?type IN (aero:VolNational, aero:VolInternational))
} ORDER BY ?numero""")
print("=== TABLEAU DES VOLS (départs d'Alger) ===")
print(f"{'Vol':8}{'Départ':8}{'Arrivée':9}{'Porte':7}{'Statut':11}Type")
for v in vols:
    print(f"{v['numero']:8}{v['dep']:8}{v['arr']:9}{v['porte']:7}{nom(v['statut']):11}{nom(v['type'])}")

print("\n=== ALERTES ===")
for r in requete("SELECT ?n WHERE { ?v aero:aPourStatut aero:Retarde ; aero:numeroVol ?n . }"):
    pax = requete(f"""SELECT ?p ?nm WHERE {{ ?x aero:voyageSur ?v ; aero:prenom ?p ; aero:nom ?nm .
                       ?v aero:numeroVol ?n . FILTER(STR(?n) = "{r['n']}") }}""")
    print(f"Retard  : le vol {r['n']} est retardé ; passagers à prévenir : " + ", ".join(f"{p['p']} {p['nm']}" for p in pax))
for r in requete("""SELECT ?a ?b WHERE { ?v1 aero:enConflitAvec ?v2 . ?v1 aero:numeroVol ?a . ?v2 aero:numeroVol ?b .
                    FILTER(STR(?v1) < STR(?v2)) }"""):
    print(f"Conflit : les vols {r['a']} et {r['b']} ont la même porte (ou le même pilote) au même horaire.")

print("\n=== DESTINATIONS (données Wikidata via owl:sameAs) ===")
dest = requete("""SELECT DISTINCT ?code ?wd WHERE { ?v aero:aeroportArrivee ?a . ?a aero:codeIATA ?code ; owl:sameAs|^owl:sameAs ?wd .
                  FILTER(STRSTARTS(STR(?wd), "http://www.wikidata.org/entity/")) } ORDER BY ?code""")
try:
    ids = "|".join(d["wd"].rsplit("/", 1)[-1] for d in dest)
    url = "https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "wbgetentities", "ids": ids, "props": "claims", "format": "json"})
    data = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "AeroOnto-test/1.0"}), timeout=20))
    for d in dest:
        e = data["entities"][d["wd"].rsplit("/", 1)[-1]]["claims"]
        oaci = e["P239"][0]["mainsnak"]["datavalue"]["value"]
        c = e["P625"][0]["mainsnak"]["datavalue"]["value"]
        alt = e["P2044"][0]["mainsnak"]["datavalue"]["value"]["amount"].lstrip("+")
        print(f"{d['code']} : OACI = {oaci} ; coordonnées = ({c['latitude']:.4f}, {c['longitude']:.4f}) ; altitude = {alt} m")
except Exception as ex:
    print("Wikidata inaccessible :", ex)
