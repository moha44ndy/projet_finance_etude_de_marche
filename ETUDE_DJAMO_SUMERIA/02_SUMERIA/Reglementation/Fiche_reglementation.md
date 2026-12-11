# Sumeria / Lydia Solutions - Cadre réglementaire (P2)

**Dernière mise à jour :** 2026-12-11

## Statut

| Élément | Contenu | Source |
|---------|---------|--------|
| Autorité | ACPR | SRC-005 ; **SRC-054** (fiche Regafi) |
| Statut | EME agréé, services de paiement | SRC-005 ; SRC-006 ; SRC-054 |
| CIB / REGAFI | 17598 / 62677 | SRC-005 ; SRC-054 |
| LEI | 969500QSNRGXSLE3GM34 | SRC-054 |
| ORIAS | 18 007 465 (ALPSI Bitpanda) | SRC-011 |
| Agent PSP | TINK AB (PIS/AIS) - mentions légales | SRC-011 |
| AIS / PIS (propre) | Listés actifs sur fiche Regafi (depuis 17/06/2025) | SRC-054 |
| Données | CNIL ; RGPD (déclaré support) | SRC-035 |
| Cantonnement | Art. L. 526-32 CMF | SRC-035 |

## Cadres applicables (synthèse)

| Cadre | Statut du texte | Impact pour Sumeria |
|-------|-----------------|---------------------|
| **DSP2** | Adoptée / applicable | SCA, droits utilisateurs, open banking | SRC-036 |
| **DME2** / régime EME | Applicable | Émission ME, capital, activité | Cadre UE |
| **LCB-FT** | CMF L.561-2 : EME assujetti | KYC, vigilance, Tracfin | SRC-037 |
| **RGPD** | Applicable | Traitement données, hébergement UE | SRC-011 ; SRC-035 |
| **DORA** | Règlement UE résilience | PCA/PRA, risque tiers (déclaré appliqué) | SRC-035 |
| **DSP3 / PSR** | Suivre statut à date du rapport | Ne pas traiter comme déjà applicable sans vérif | - |

## Impact stratégique

- Coûts de conformité élevés (SCA, LCB-FT, DORA, cantonnement).
- Design produit orienté sécurité = argument concurrentiel vs pure UX.
- Open banking via TINK = dépendance partenaire réglementée.
- Pas de FGDR « banque » sur l’EME lui-même : protection via cantonnement (+ FGDR sur la banque de cantonnement si défaillance de celle-ci - selon support).
