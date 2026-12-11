# Sumeria - Innovation technologique (Mohamed Ndiaye)

**Dernière mise à jour :** 2026-12-11

| Thème | Confirmé | Déclaré (entreprise) | Hypothèse d'analyse | Source |
|-------|----------|----------------------|---------------------|--------|
| Application mobile Sumeria | Oui | Compte principal possible | Canal cœur | SRC-005 ; SRC-035 |
| Hébergement | Google Cloud ; datacenters **Belgique** | Sites soumis droit FR | Données dans l’UE → facilite RGPD | SRC-011 |
| Open banking | Mandat **TINK AB** (PIS/AIS) ; support « Banques externes » ; **API DSP2** publiées (GitHub) | Agrégation + initiation ; API AIS/PIS/cartes pour PSP agréés | Conformité DSP2 + feature produit réelle | SRC-011 ; SRC-051 ; SRC-058 |
| Appareil de confiance | - | 1 téléphone à la fois ; web autorisé depuis mobile | Réduit account takeover | SRC-035 |
| Authentification forte | Cadre SCA DSP2 applicable | MDP + device + biométrie / code ; auth silencieuse opérateur | Coût UX vs fraude | SRC-035 ; SRC-036 |
| Blindage mobile | - | **Promon** (RASP / shielding) ; détection root/jailbreak | Sécurité mobile différenciante (déclaré) | SRC-035 |
| Supervision cyber | - | Équipes internes + **Intrinsec** (ANSSI) 24/7 | Coût conformité / confiance | SRC-035 |
| Cartes virtuelles one-shot | - | Recommandées pour achats ponctuels | Réduit fraude e-commerce | SRC-035 |
| IBAN one-way | - | Réception seule, refuse prélèvements | Feature sécurité produit | SRC-035 |
| Vérif nom/IBAN | - | Contrôle correspondance bénéficiaire | Réduit fraude virement | SRC-035 |
| Tokénisation / PCI | - | PCI DSS ; données tokénisées | Standard paiements | SRC-035 |
| Résilience | - | PCA/PRA ; réplication ; **DORA** cité | Cadre UE résilience financière | SRC-035 |
| Cantonnement fonds | Cadre L.526-32 | Compte cantonnement EC EEE | Confiance ≠ FGDR direct sur EME | SRC-035 |
| Stack microservices interne | - | - | **Non documenté** | - |
| IA antifraude | - | IA + scans vulnérabilités (support) | Déclaratif - ne pas surspécifier | SRC-035 |

---

## Évolution technique / réglementaire

| Avant | Après agrément EME |
|-------|---------------------|
| Modèle agent (anciennes CGU : Okali, Treezor…) | IBAN propre / services sous Lydia Solutions (support / presse) |
| Dépendance forte partenaires émission | Plus d’autonomie produit (déclaré) |

→ Distinguer **héritage Lydia P2P** et **stack compte Sumeria** sous EME.

---

## Lien hypothèse

Chez Sumeria, la tech documentée porte surtout sur **sécurité, confiance et upsell** (cartes virtuelles, Sumeria+) dans un marché où l’accès bancaire n’est plus le goulot d’étranglement - contrairement à Djamo.
