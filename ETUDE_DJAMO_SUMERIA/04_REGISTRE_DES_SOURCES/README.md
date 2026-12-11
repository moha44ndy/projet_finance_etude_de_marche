# Registre des sources (Tableau C)

Fichier maître : [`registre_sources.csv`](registre_sources.csv)

## Champs

| Champ | Contenu attendu |
|-------|-----------------|
| ID | SRC-001, SRC-002, … |
| Entreprise | Djamo / Sumeria / Réglementation / Comparaison |
| Theme | Tarification, Autorisation, Financement, etc. |
| Information_extraite | Fait précis extrait |
| Source | Nom du document |
| URL | Lien direct |
| Date_document | Date indiquée par la source |
| Consultation | Date de consultation par l'équipe |
| Fiabilite | Officielle / Réglementaire / Déclaration entreprise / Presse / Secondaire |
| Statut | Vérifié / À recouper / Incertain |
| Notes | Précisions, limites |

## Règles

1. **Aucun fait** dans les fiches entreprise ou tableaux A/B sans ID SRC.
2. Archiver une copie locale (PDF) dans le sous-dossier thématique quand possible.
3. Passer le statut à `Vérifié` uniquement après confrontation à ≥1 autre source ou confirmation sur document officiel.
4. Les chiffres déclarés par l'entreprise restent `Déclaration entreprise` même s'ils sont sur le site officiel.
