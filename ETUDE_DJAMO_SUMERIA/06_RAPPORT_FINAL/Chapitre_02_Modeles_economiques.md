# Chapitre 2 — Modèles économiques

**Lead :** Mohamed Ndiaye (finance / business)  
**Statut :** Brouillon v1.1 — 2026-12-11 (passe critique finance)  
**Chaîne :** Modèle  

---

## 2.1 Logique commune : freemium app-first

Djamo et Sumeria monétisent une **base utilisateurs** via un accès gratuit (ou basique) puis des **options payantes** et des **frais d’usage**. La comparaison porte sur les **mécanismes tarifaires documentés**, pas sur un CA Djamo (non communiqué) ni sur un mix de revenus audité.

---

## 2.2 Djamo — plusieurs modèles selon l’entité

### 2.2.1 Djamo Côte d’Ivoire (EP) — grille SRC-002

| Mécanisme | Free / Virtuelle | Premium |
|-----------|------------------|---------|
| Abonnement | 0 | **2 000 FCFA / mois** |
| Recharge Mobile Money | **1 %** | **1 %** |
| Transfert → MM | 1,5 % ; Wave **2,5 %** (min 150 F) | 0 F puis 1 % après 1 M F ; Wave 1 % puis 2 % |
| Hors UEMOA | 200 F + change | 200 F + change |
| Transferts Djamo↔Djamo | 0 | 0 |

**Lecture :** acquisition via Free ; monétisation documentée par abonnement + **commissions sur les ponts MM**.  
**Hypothèse d’analyse :** ces commissions peuvent rémunérer le coût d’interopérabilité — plausible au regard de la grille, **non démontré** comptablement (poids du poste NC).

Cashback Premium TPE limité (1 %, max 2 000 F/semaine).

### 2.2.2 Djamo Finances (SFD) — SRC-059 / 060

| Produit | Mécanisme de revenu |
|---------|---------------------|
| Épargne | Taux 3,5 % → 6 % selon durée ; plafond rémunération 10 M FCFA ; FGDR-UMOA |
| Crédit | Commission + intérêts (TEG) ; support : 0,78 % + dossier 1 % + décaissement optionnel 3 % |

Ces produits sont **hors périmètre EP** : l’art. 8 Instruction 001-01-2024 **interdit** à l’EP le crédit et la rémunération d’un compte de paiement (G-R05). Le véhicule **SFD** (Djamo Finances) est la **voie retenue** pour les offrir — contrainte réglementaire + **choix** d’architecture, pas une déduction mécanique unique de l’art. 8.

### 2.2.3 Djamo Invest (AA)

Pas de dépôt de fonds/titres (SRC-056) : modèle d’**intermédiation** / mise en relation, pas de PNB type banque. Poids dans les revenus **non public**.

### BMC synthétique (Djamo CI — cœur documenté)

Voir `01_DJAMO/Modele_Economique/BMC.md`. Ressources clés : agrément EP, app, partenariats banques/EME pour la ME, rails MM. Partenaires cartes CI : programmes **BGFI** et **ECOBANK** coexistent (SRC-062) ; BCEAO liste BGFI×Djamo CI et Ecobank×Djamo au SN (SRC-016).

---

## 2.3 Sumeria — freemium sous EME (SRC-014)

Version tarifaire figée : **24/04/2026**.

| Offre | Prix (ordre de grandeur) | Logique |
|-------|--------------------------|---------|
| Carte Basique | 0 € | Acquisition |
| Standard / Noire | Abonnements mensuels / annuels | Upsell confort & plafonds |
| Sumeria+ | Option budget / épargne assistée | Upsell usage |
| Compte rémunéré | **1 %** brut ; boost **2 %** 3 premiers mois | Attraction dépôts / usage carte (conditions) |
| Inactivité | Frais possibles (annexe) | Pénaliser les comptes dormants |

**Lecture :** monétisation surtout par **abonnements cartes** et options, dans un marché où le gratuit d’appel est la norme concurrentielle. Quote-part Lydia P2P vs Sumeria dans le PNB : **NC** (G-F08).

Partenaires : TINK (open banking), Bitpanda (RTO), Google Cloud — coûts de conformité et de stack intégrés au modèle (SRC-011).

---

## 2.4 Comparaison des modèles

| | Djamo | Sumeria |
|-|-------|---------|
| Unité de monétisation visible | FCFA / % flux + abo | € / abo cartes |
| Dépendance externe | Forte (MM + banques/EME partenaires) | Émission ME propre ; partenaires tech (Tink, etc.) |
| Diversification documentée | EP + SFD (+ Invest) — poids NC | EME + marque Lydia (même société) — mix NC |
| Régulation → offre | Art. 8 : hors-EP obligatoire pour crédit/intérêts ; SFD = choix retenu | EME : pas de crédit bilan documenté ; projet EC = presse, non obtenu |

**Lien hypothèse :** la technologie (app, freemium, cartes) rend la monétisation **opérable**, mais la **forme** des revenus observée combine environnement réglementaire, structure de marché (MM vs digital saturé) et **décisions** commerciales — elle n’est pas « dictée » par un seul facteur.

---

## 2.5 Transition

Le chapitre 3 précise quelles briques technologiques rendent ces modèles opérables (interop MM, sécurité, open banking, API).
