# Chapitre 1 - Présentation des entreprises et environnement

**Responsable :** Samuel Ouattara  

## 1.1 Unités d’analyse

L’étude ne compare pas deux banques homogènes. Elle compare deux organisations **app-first** dont la marque visible ne coïncide ni avec une seule entité juridique, ni avec l’ensemble des activités de l’application. Toute affirmation précise le niveau : marque, société, établissement agréé, partenaire (banque, émetteur ME, réseau Visa, prestataire technique).

## 1.2 Djamo - entités, statuts, activités

![Architecture multi-entités Djamo](figures/02_entites_djamo.png)

Djamo, fondée en Côte d’Ivoire (Hassan Bourgi, Régis Bamba - SRC-009, déclaratif / presse), propose une application de services financiers digitaux. L’offre visible ne relève pas d’une seule société.

| Entité | Forme | Statut / autorisation | Activités documentées | Source |
|--------|-------|----------------------|----------------------|--------|
| **Djamo Côte d’Ivoire SA** | EP | **EP.CI.005/2025** | Compte de paiement, interface app-carte, transferts, ponts MM | SRC-018 ; SRC-001 |
| **Djamo Sénégal** | EP | **EP.SN.010/2025** | Expansion paiements | SRC-018 |
| **Djamo Finances SA** | SFD | **A-1-1/25-1** | Crédit, épargne (périmètre SFD) | SRC-059 ; SRC-004 |
| **Djamo Invest SAS** | AA | **AA/2023-04** (AMF-UMOA) | Mise en relation ; **sans** dépôt de fonds/titres | SRC-056 |

Les autorisations d’une entité **ne se transfèrent pas** automatiquement à la marque ni aux autres sociétés. Crédit et épargne rémunérée ne sont pas des activités de l’EP (voir chapitre 6, art. 8).

### Cartes, monnaie électronique et partenaires - distinctions

| Rôle | Lecture pour Djamo CI |
|------|------------------------|
| **Distributeur de ME** | Djamo sous responsabilité d’un émetteur (SRC-012 ; SRC-017) |
| **Émetteur de ME / banque partenaire** | Banque ou EME partenaire - pas Djamo EP |
| **Réseau de paiement** | Visa (cartes) |
| **Prestataire technique** | Non documenté publiquement de façon complète (stack NC) |

**Registre BCEAO (SRC-016, au 28/02/2026) :**  
- Côte d’Ivoire : **BGFI Bank × Djamo CI** (cartes prépayées BGFI CI-DJAMO) ;  
- Côte d’Ivoire : **Ecobank CI × XPRESS** (**pas** Djamo) ;  
- Sénégal : **Ecobank Sénégal × Djamo**.

**Documentation commerciale CI (SRC-062) :** colonnes distinctes « Carte physique BGFI » et « Carte physique ECOBANK ». Cette coexistence **ne prouve pas à elle seule** le rôle juridique exact de chaque partenaire.  
**CGU CI (SRC-017) :** formulation « sous la responsabilité de l’émetteur ou ECOBANK » - clause à lire dans son contexte, **sans en déduire** qu’Ecobank est nécessairement l’émetteur légal de toutes les cartes Djamo.

**Contradiction documentaire (annexe B) :** l’offre commerciale CI affiche BGFI et ECOBANK ; le registre BCEAO ne liste pas un partenariat Ecobank–Djamo en Côte d’Ivoire. L’étude affirme ce qui est listé BCEAO, signale l’écart commercial, et n’invente pas un second partenariat BCEAO.

### Marché ivoirien / UMOA

Dominance du Mobile Money. **Deux familles de chiffres distinctes (SRC-061 ; SRC-027) :** (1) parts ARTCI 2025 sur le périmètre opérateurs télécoms MM - Orange 58,1 %, MTN 27,5 %, Moov 14,4 % ; (2) chiffres **revendiqués par Wave** et relayés par la presse (~60 % de parts, 21 millions de comptes) - ce ne sont **pas** des statistiques indépendantes ARTCI, Wave étant hors de ce périmètre. Djamo se positionne sur l’accès compte/carte et l’interopérabilité MM plutôt que sur une substitution frontale au rail Wave (lecture stratégique, SRC-028).

### Échelle (signaux, non comptes)

| Indicateur | Ordre de grandeur | Nature | Source |
|------------|-------------------|--------|--------|
| Utilisateurs | ~1–1,5 M | Déclaratif | SRC-003 ; SRC-030 |
| Volumes | > 4,5 Md$ cumul | Déclaratif | SRC-030 |
| Levées | ~30 M$ | Presse / entreprise | SRC-010 |
| CA annuel | - | **Non communiqué** | - |

## 1.3 Sumeria / Lydia Solutions - marque, société, statut

![Lydia Solutions : une EME, deux marques à périmètres distincts](figures/03_entites_sumeria.png)

| Niveau | Contenu | Source |
|--------|---------|--------|
| **Marque** | Sumeria (lancée 2024) - compte quotidien | SRC-048 |
| **Société** | **Lydia Solutions** SAS (Paris), aussi éditrice de Lydia (P2P) | SRC-005 |
| **Statut** | Établissement de **monnaie électronique** ACPR | SRC-005 ; SRC-054 |
| **Identifiants** | CIB **17598** ; REGAFI **62677** ; SIREN 534 479 589 | SRC-054 |
| **Ce que ce n’est pas** | Banque ; garantie FGDR « dépôt bancaire » sur l’EME lui-même | Ch. 6 |

Une demande d’agrément d’établissement de crédit est évoquée en **presse** ; au 11/12/2026, le registre public maintient le statut EME.

### Marché français

Compte digital mature et concurrentiel (ordres de grandeur clients : BoursoBank ~8,8 M, Revolut ~7 M - SRC-029, presse / enquêtes). L’enjeu n’est plus l’accès primaire aux paiements, mais la capacité à devenir un compte de référence - **contexte de marché**, non preuve d’usage effectif « compte principal » chez Sumeria.

### Échelle

| Indicateur | Valeur | Nature | Source |
|------------|--------|--------|--------|
| Cartes activées | 2,1 M fin 2025 | Déclaratif / enquête | SRC-029 |
| Utilisateurs (site) | « 5 millions » | Chiffre déclaré, sans définition publique précise du périmètre ni de la période de mesure | SRC-045 |
| Objectif clients | 5 M d’ici 2027 | **Objectif annoncé en 2024**, non un résultat atteint | SRC-020 |
| Note App Store FR | ~4,6/5 | Relevé daté du **11/12/2026** (App Store français) | SRC-049 |
| PNB / résultat | Voir ch. 5 | Presse (pas comptes détaillés lus) + avis BALO | SRC-019 ; SRC-064 ; SRC-055 ; SRC-065 |

## 1.4 Positionnement comparé

| Dimension | Djamo | Sumeria / Lydia Solutions |
|-----------|-------|---------------------------|
| Problème de marché | Inclusion / cash–MM | UX et compte digital de référence |
| Entités | EP + SFD + AA | Une EME (**Lydia Solutions**) portant deux marques à périmètres distincts : **Lydia** (P2P historique) et **Sumeria** (compte quotidien) |
| Émission ME | Partenaire | Directe (EME) |
| Information financière | CA NC | PNB/perte presse 2024–2025 |

Le même type d’offre (compte mobile, carte, app) s’insère dans deux environnements distincts. Ces environnements **cadrent** les options de modèle ; ils ne les déterminent pas seuls - ce que les chapitres 2, 6 et 7 précisent.
