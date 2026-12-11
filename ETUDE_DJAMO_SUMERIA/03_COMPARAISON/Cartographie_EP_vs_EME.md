# Cartographie réglementaire - EP (Djamo) vs EME (Sumeria)

**Lead :** Samuel Ouattara (réglementation)  
**Dernière mise à jour :** 2026-12-11  
**Objectif :** montrer comment le statut réglementaire structure produits, partenaires, coûts et stratégie - pas un cours de droit isolé.

---

## 1. Qui est quoi ?

| | Djamo Côte d'Ivoire | Sumeria (Lydia Solutions) |
|-|---------------------|---------------------------|
| Statut principal | **Établissement de paiement (EP)** | **Établissement de monnaie électronique (EME)** |
| Identifiant | **EP.CI.005/2025** (agrément 04/09/2025) | CIB **17598** · REGAFI **62677** |
| Superviseur | **BCEAO** (UMOA) | **ACPR** (France) + cadre UE |
| Texte pivot | Instruction BCEAO **n°001-01-2024** | Code monétaire et financier + DSP2 / DME2 |
| Autres entités groupe | **Djamo Finances** = SFD (crédit/épargne) ; Djamo Sénégal = EP.SN.010/2025 | Une SAS pour Lydia + Sumeria ; ORIAS (ALPSI Bitpanda) |
| Sources | SRC-007 ; SRC-018 ; SRC-004 | SRC-005 ; SRC-006 |

---

## 2. Ce que le statut autorise / interdit (synthèse)

### Côte d'Ivoire / UMOA - EP (Instruction 001-01-2024)

| Point | Contenu (synthèse) | Source |
|-------|-------------------|--------|
| Objet EP | Fournir **exclusivement** un ou plusieurs services de paiement (art. 5) dans les limites de l’agrément | SRC-007 |
| Services de paiement | Versements/retraits, virements/prélèvements, cartes, transferts, émission/acquisition d’instruments, etc. (art. 4) | SRC-007 |
| Interdits EP | Opérations listées à l’art. 8 (notamment hors périmètre paiement - lire texte pour citation exacte en rédaction) | SRC-007 |
| Capital social mini | Selon services : jusqu’à **100 M FCFA** pour services i) à vi) (art. 11) | SRC-007 |
| Monnaie électronique / cartes | Émission ME : cadre EME / banques ; Djamo distribue via **partenariat banque** (BGFI listé ; Ecobank CGU) | SRC-016 ; SRC-012 |
| Crédit / épargne rémunérée | Pas via l’EP seul → **SFD** Djamo Finances | SRC-001 ; SRC-004 |

### France / UE - EME (Lydia Solutions)

| Point | Contenu (synthèse) | Source |
|-------|-------------------|--------|
| Objet EME | Émettre / gérer la **monnaie électronique** + fournir des **services de paiement** | SRC-005 ; SRC-006 |
| Protection des fonds | Cantonnement (art. **L. 526-32** CMF) chez un établissement de crédit EEE | SRC-035 (support Sumeria) |
| DSP2 | Cadre services de paiement, SCA, open banking (PIS/AIS) | Cadre UE - SRC-036 |
| LCB-FT | EME assujetti (art. **L. 561-2** CMF) | SRC-037 |
| RGPD / CNIL | Protection des données ; hébergement Google Cloud (Belgique) cité mentions légales | SRC-011 ; SRC-035 |
| Open banking | Agent PSP de **TINK AB** pour initiation de paiement / info comptes | SRC-011 |

---

## 3. Impact sur le modèle économique (lien hypothèse)

| Dimension | Effet côté Djamo | Effet côté Sumeria |
|-----------|------------------|---------------------|
| **Produits** | Paiements/carte via EP + partenaires ; crédit via SFD | Compte ME / paiement sous un seul agrément EME |
| **Partenaires** | Dépendance banques (émission cartes/ME) | Moins de dépendance émetteur tiers ; partenaires tech (TINK, cloud) |
| **Coûts** | Agrément EP, conformité BCEAO, partage éco avec banque | Capital EME, cantonnement, DSP2/SCA, LCB-FT, DORA (déclaré) |
| **Expansion** | Nouvel EP local (ex. Sénégal) | Passeport UE / éventuel agrément crédit (presse - à suivre) |
| **Création de valeur** | Inclusion via accès paiement+carte dans écosystème MM | UX sécurisée + monétisation freemium sur marché saturé |

**Lecture P2 pour l’hypothèse :** l’innovation technologique ne crée pas de valeur « toute seule » : le **cadre EP vs EME** décide ce qui peut être internalisé (émission ME, IBAN propre) ou externalisé (partenariat banque).

---

## 4. Points à approfondir (Samuel)

- [ ] Citer art. 8 Instruction 001-01-2024 (interdits EP) avec extrait exact
- [ ] Instruction UMOA monnaie électronique **008-05-2015** (citée CGU Djamo)
- [ ] Statut exact DSP3/PSR à la date de rédaction du rapport
- [ ] Demande d’agrément établissement de crédit Lydia (presse) - distinguer fait / projet
