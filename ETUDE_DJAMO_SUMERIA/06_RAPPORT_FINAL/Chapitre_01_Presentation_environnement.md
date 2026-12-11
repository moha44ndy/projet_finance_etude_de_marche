# Chapitre 1 — Présentation et environnement

**Lead :** Samuel Ouattara (environnement) — relecture Mohamed  
**Statut :** Brouillon v1.1 — 2026-12-11 (passe critique ch.1/6)  
**Chaîne :** Environnement  

> **Rappel méthodo :** les chiffres issus de presse ou de déclarations d’entreprise sont signalés comme tels. Les agréments reposent sur des registres ou décisions officielles (SRC). Aucune formulation ne doit être plus certaine que sa source.

---

## 1.1 Problématique et périmètre

Cette étude compare deux fintechs de compte mobile — **Djamo** (Côte d’Ivoire / Afrique de l’Ouest francophone) et **Sumeria** (France, marque de **Lydia Solutions**) — pour analyser **comment l’innovation technologique crée de la valeur** selon le modèle économique et l’environnement réglementaire (orientation B+A+C).

L’hypothèse de départ (à tester, non à présupposer) est que la technologie améliore l’expérience client, l’efficacité et le développement commercial, **mais** que son impact dépend du modèle et du cadre réglementaire (`Orientation_validee.md`).

Le périmètre n’est **pas** « Djamo vs Sumeria comme deux banques homogènes », mais deux organisations **app-first** opérant sous des **statuts et architectures juridiques distincts**. La marque ne doit jamais être confondue avec une seule entité juridique.

---

## 1.2 Djamo — identité et environnement

### Identité

Djamo, fondée en Côte d’Ivoire (Hassan Bourgi, Régis Bamba), est une **marque** d’application de services financiers digitaux. L’offre visible (compte de paiement, interface carte Visa, transferts, ponts Mobile Money) est principalement portée par des **établissements de paiement** ; l’épargne/crédit et l’investissement relèvent d’**entités distinctes**, pas de l’EP seul (SRC-001 ; SRC-009 ; tableau ci-dessous).

| Entité | Rôle documenté | Autorisation | Source |
|---------|----------------|--------------|--------|
| Djamo Côte d’Ivoire | Services de paiement / compte de paiement / interface app-carte | EP **EP.CI.005/2025** | SRC-018 |
| Djamo Sénégal | Expansion paiements | EP **EP.SN.010/2025** | SRC-018 |
| Djamo Finances SA | Crédit, épargne, compte courant (périmètre SFD) | SFD **A-1-1/25-1** | SRC-059 |
| Djamo Invest SAS | Mise en relation MFR | AA **AA/2023-04** (AMF-UMOA/2023/400) | SRC-056 |

**Partenaires cartes / ME (hors groupe Djamo) :** en CI, programmes **BGFI** et **ECOBANK** **coexistent** (cartes physiques distinctes — support Djamo, SRC-062). Liste BCEAO des partenariats ME : **BGFI Bank × Djamo CI** ; **Ecobank Sénégal × Djamo** pour le SN (SRC-016). CGU : Djamo = **distributeur**, émission chez la banque/EME (SRC-017). Voir `Note_BGFI_vs_Ecobank.md`.

### Environnement de marché

Le marché ivoirien est structuré par la **dominance du Mobile Money** (Orange, MTN, Moov dans les statistiques ARTCI ; Wave comme acteur fintech majeur). Wave revendique **60 %** de parts de marché et **21 millions** de comptes (déclaration du DG, conf. avril 2026) : chiffre **concurrent déclaratif**, non repris tel quel dans le rapport ARTCI 2025, qui ne couvre que les opérateurs télécoms (SRC-061).

**Hypothèse d’analyse (non preuve concurrentielle) :** Djamo se positionne plutôt sur l’**accès** (compte de paiement + interface carte Visa) et l’interopérabilité avec le MM que sur une substitution frontale au rail Wave (SRC-028 ; fiche positionnement).

### Échelle déclarée (non audité)

| Indicateur | Valeur | Nature | Source |
|------------|--------|--------|--------|
| Utilisateurs | ~1–1,5 M (selon communiqués / site) | Déclaratif | SRC-010 ; SRC-030 |
| Transactions cumulées | > 4,5 Md$ depuis le lancement | Déclaratif | SRC-031 |
| Levées | ~30 M$+ (dont série B 17 M$ 2025) | Presse / CP | SRC-010 |
| CA annuel | **Non communiqué** | NC | G-F01 |

---

## 1.3 Sumeria / Lydia Solutions — identité et environnement

### Identité

**Sumeria** est la marque de **compte de paiement / monnaie électronique** mobile lancée en **2024** par **Lydia Solutions** SAS (Paris), qui édite aussi l’application **Lydia** (P2P / cagnottes). La société est un **établissement de monnaie électronique** agréé ACPR — **pas** une banque : CIB **17598**, REGAFI **62677** (SRC-005 ; SRC-054).

| Élément | Contenu | Source |
|---------|---------|--------|
| Siège | 14 avenue de l’Opéra, 75001 Paris | SRC-005 |
| Capital (mentions, 11/12/2026) | 1 794 792 € | SRC-005 |
| IBAN | Français (BIC LYDI) | SRC-048 |
| Open banking | Mentions : mandat d’**agent PSP** de **TINK AB** (PIS/AIS) ; feature « banques externes » ; API DSP2 publiées — coexister sans assimiler tout AIS/PIS à une seule modalité | SRC-011 ; SRC-051 ; SRC-058 |

Une demande d’agrément d’**établissement de crédit** est évoquée en presse : au 11/12/2026, le registre public et les mentions légales maintiennent le statut **EME** — projet ≠ agrément obtenu (G-R11).

### Environnement de marché

Le marché français du compte digital est **mature et concurrentiel** (BoursoBank, Revolut, N26, banques en ligne). L’enjeu de marché n’est plus l’accès primaire aux services de paiement, mais de devenir un **compte de référence** pour une base déjà digitalisée, via UX et monétisation (mind Fintech n°397 — SRC-029). Cela décrit le **contexte concurrentiel**, non une preuve que Sumeria est déjà le compte principal de ses utilisateurs.

### Échelle et finance publique

| Indicateur | Valeur | Nature | Source |
|------------|--------|--------|--------|
| Cartes activées | **2,1 M** fin 2025 (vs 1,7 M N-1) | Déclaratif / enquête mind | SRC-029 |
| PNB 2024 | **22,6 M€** (+28 %) | Presse sur comptes publiés | SRC-019 |
| Perte nette 2024 | **19,3 M€** | Presse | SRC-019 |
| « 20 M€ revenus » | Agrégat Les Echos | **≠** assimilable au PNB sans comptes | SRC-034 |
| Levées cumulées | ~227–235 M€ | Presse / tours | SRC-022 |

Publication BALO 10/09/2025 : existence des comptes 2024 confirmée ; le PDF BALO ne contient **pas** les montants (SRC-055).

---

## 1.4 Positionnement comparé (environnement)

| Dimension | Djamo | Sumeria |
|-----------|-------|---------|
| Problème client dominant (lecture) | Inclusion / cash-MM | UX & compte de référence digital |
| Entités du groupe documentées | **Multi-entités** : EP + SFD + AA | **Lydia Solutions** (EME) pour Sumeria + Lydia |
| Partenaires structurants | Banques/EME (ME-cartes) ; opérateurs MM | Tink (agent PSP) ; Bitpanda ; cloud |
| Rail critique | Mobile Money | Open banking / concurrence néobanques |
| Monétisation visible | Freemium FCFA + % flux | Freemium € + abonnements cartes |
| Information financière | Asymétrie forte (CA NC) | PNB/résultat via presse + BALO |

**Lecture pour la chaîne analytique :** le même type d’offre (compte mobile + carte + app) s’insère dans deux **environnements** différents. Cela **cadre** les options de modèle et de valeur analysées ensuite — sans en faire l’unique cause, et sans désigner un « gagnant ».

---

## 1.5 Transition vers le chapitre 2

Le chapitre 2 détaille les **Business Model Canvas** et les grilles tarifaires (Djamo CI SRC-002 ; Djamo Finances SRC-059 ; Sumeria SRC-014), en maintenant la séparation entité par entité.
