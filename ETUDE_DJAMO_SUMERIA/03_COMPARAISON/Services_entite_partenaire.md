# Tableau services × entité × partenaire (Commun - G-R03/G-R04/G-R12)

**Objectif :** éviter de présumer qu’« EP » ou « EME » couvre tout le catalogue.  
**Date :** 2026-12-11

---

## A. Périmètre Djamo (Côte d'Ivoire / Sénégal)

| Service / offre | Entité responsable (repère) | Autorisation / cadre | Partenaire éventuel | Qui fait quoi | Sources |
|-----------------|----------------------------|----------------------|---------------------|---------------|---------|
| App, compte, transferts, paiements | **Djamo Côte d'Ivoire** | EP **EP.CI.005/2025** | - | Prestataire services de paiement | SRC-001 ; SRC-018 |
| Carte Visa prépayée (émission ME) | Émetteur = **Banque / EME** | Instruction **008-05-2015** | CI : programmes **BGFI** + **ECOBANK** (SRC-062) ; BCEAO CI = BGFI×Djamo ; SN = Ecobank×Djamo | Banque émet ; Djamo distribue / interface | SRC-016 ; SRC-017 ; SRC-062 |
| Abonnement Free / Premium, frais MM | Djamo CI (facturation grilles) | EP + conditions tarifaires | Opérateurs MM (Wave, etc.) | Monétisation côté app/EP | SRC-002 |
| Crédit, épargne, compte courant SFD | **Djamo Finances SA** | SFD **A-1-1/25-1** (CGU) | - | **Pas** l’EP (interdit crédit/intérêts art. 8 Instr. 001-01-2024) | SRC-004 ; G-R05 |
| Investissement / mise en relation MFR | **Djamo Invest SAS** | AMF-UMOA **AA/2023-04** (décision **2023/400**, 02/11/2023) - apporteur d’affaires ; **interdit** réception dépôts fonds/titres | - | ≠ EP / ≠ SFD | SRC-056 |
| Expansion Sénégal (paiements) | **Djamo Sénégal SARL** | EP **EP.SN.010/2025** | Ecobank SN (cartes - liste BCEAO) | EP local + partenariat carte | SRC-018 ; SRC-016 |
| Djamo Business / API | Marque / entité à préciser par contrat | API documentée | Marchands | Tech B2B | SRC-041 |

### Lecture ch. 6

« Djamo = EP » est un **repère** pour Djamo CI / SN sur les paiements.  
Les cartes ME et le crédit relèvent d’**autres régimes / entités / partenaires**.

---

## B. Périmètre Sumeria / Lydia Solutions (France)

| Service / offre | Entité responsable | Autorisation / cadre | Partenaire éventuel | Qui fait quoi | Sources |
|-----------------|--------------------|----------------------|---------------------|---------------|---------|
| App Sumeria, compte de paiement / ME | **Lydia Solutions** | EME ACPR (CIB 17598, REGAFI 62677) | - | Émission ME + services de paiement | SRC-005 ; SRC-006 |
| Cartes Basique / Standard / Noire | Lydia Solutions | EME + DSP2 | Réseaux cartes | Offre sous agrément propre | SRC-014 |
| Sumeria+ / freemium | Lydia Solutions | Conditions tarifaires | - | Monétisation | SRC-014 |
| Initiation de paiement / info comptes | Lydia Solutions **en tant qu’agent PSP** | DSP2 | **TINK AB** | Partenaire agréé Suède | SRC-011 |
| Investissement / crypto (RTO) | Lydia Solutions (ORIAS ALPSI) | ORIAS 18 007 465 | **Bitpanda Financial Services** | Intermédiation, pas banque | SRC-011 |
| Hébergement | Lydia Solutions | RGPD | **Google Cloud** (Belgique) | Infra | SRC-011 |
| App Lydia P2P (historique) | Lydia Solutions | Même société | - | Périmètre PNB global | SRC-019 ; SRC-020 |
| Cantonnement des fonds | Lydia Solutions | Art. L.526-32 CMF | Établissement de crédit EEE | Protection fonds clients | SRC-035 |

### Lecture ch. 6

« Sumeria = EME » est un **repère** pour l’offre compte/cartes opérée par Lydia Solutions.  
Certains services (PIS/AIS, crypto) passent par **partenaires** nommés dans les mentions légales.

---

## C. Comparaison express (pour ch. 7)

| | Djamo | Sumeria |
|-|-------|---------|
| Unicité juridique du catalogue | **Non** (EP + SFD + Invest + partenaires ME) | **Plus unifiée** (EME) mais partenaires tech/réglementés |
| Émission carte / ME | Externalisée (banque) | Internalisée (EME) |
| Crédit | Entité SFD séparée (art. 8 EP) | Hors cœur EME ; projet crédit (presse) = surveillance |
