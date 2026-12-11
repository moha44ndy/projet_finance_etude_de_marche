# Chapitre 6 — Cadres réglementaires

**Lead :** Samuel Ouattara (réglementation)  
**Statut :** Brouillon v1.1 — 2026-12-11 (passe critique ch.1/6)  
**Chaîne :** Régulation → modèle  

> **Repères de travail :** « CI/UMOA (EP) » et « France/UE (EME) » ne sont **pas** des statuts présumés pour tout le catalogue. Vérification **entité par entité**, activité **directe** vs **partenaire**, texte **en vigueur** vs **proposition**.  
> **Grille d’interprétation :** distinguer (1) **contraintes** réglementaires, (2) **possibilités** ouvertes par un statut, (3) **choix** stratégiques de l’entreprise, (4) leviers techno/commerciaux.

---

## 6.1 Cadre UMOA / Côte d’Ivoire — Djamo

### 6.1.1 Établissements de paiement

Djamo Côte d’Ivoire SA figure sur la liste BCEAO des EP agréés : **EP.CI.005/2025** (agrément 04/09/2025). Djamo Sénégal SARL : **EP.SN.010/2025** (SRC-018).

L’Instruction **n°001-01-2024** encadre les services de paiement dans l’UMOA. L’**article 8** liste les opérations **interdites** aux EP (extrait local G-R05 / SRC-007), notamment :

1. accorder du crédit de quelque manière que ce soit ;  
2. verser des intérêts ou toute rémunération sur les fonds d’un compte de paiement ;  
3. opérer sur moyens cambiaires (chèque, lettre de change, billet à ordre, crédit documentaire) ;  
4. recourir à des distributeurs pour fournir des **services de paiement** ;  
5. placer les fonds des comptes de paiement hors des placements autorisés (avec ratios a–c).

**Lecture analytique (sans causalité excessive) :**

| Élément | Nature |
|---------|--------|
| Interdits 8-1 et 8-2 | **Contrainte** : crédit et épargne rémunérée **ne peuvent pas** être portés par l’EP |
| Existence de Djamo Finances (SFD) | **Choix** d’architecture (parmi les voies possibles) pour offrir ces services **hors** EP |
| Agrément AA Djamo Invest | **Choix** distinct ; **pas** une conséquence de l’art. 8 |

→ Formuler : l’art. 8 **explique pourquoi** l’EP seul ne suffit pas pour crédit/épargne rémunérée ; il **n’explique pas à lui seul** toute l’architecture multi-entités.

**Anti-confusion (art. 8-4) :** l’interdiction de « distributeurs » porte sur la distribution de **services de paiement** de l’EP. Elle ne doit pas être confondue avec le statut de **distributeur de monnaie électronique** sous l’Instruction **008-05-2015** (G-R05 ; G-R06).

### 6.1.2 Monnaie électronique et cartes

Les cartes prépayées co-brandées s’inscrivent dans l’Instruction **n°008-05-2015** (émission / distribution de ME). Les CGU Djamo CI précisent que Djamo agit comme **distributeur** sous la responsabilité de l’**émetteur** (banque/EME) (SRC-017).

| Rôle | Qui | Source |
|------|-----|--------|
| Établissement de paiement (app, paiements) | Djamo CI / SN | SRC-018 |
| Programmes cartes CI | **BGFI** et **ECOBANK** (deux colonnes d’offre / plafonds) | SRC-062 |
| Partenariat ME listé BCEAO (CI) | **BGFI Bank × Djamo CI** | SRC-016 |
| Partenariat ME listé BCEAO (SN) | **Ecobank Sénégal × Djamo** | SRC-016 |
| Distributeur / interface | Djamo | SRC-017 |

→ Ne pas écrire « Djamo émet la monnaie électronique ».  
→ Ne pas écrire « BGFI **ou** Ecobank » comme alternative exclusive en CI : l’offre documentée est **dual** (SRC-062) ; la liste BCEAO CI ne cite explicitement que BGFI×Djamo (`Note_BGFI_vs_Ecobank.md`).

### 6.1.3 SFD et AMF-UMOA

| Entité | Cadre | Effet sur le modèle | Nature |
|--------|-------|---------------------|--------|
| Djamo Finances | SFD **A-1-1/25-1** ; FGDR-UMOA ; épargne 3,5–6 % | Revenus intérêts / crédit **hors** EP | Contrainte art. 8 + **choix** SFD (SRC-059) |
| Djamo Invest | AA **AA/2023-04** ; décision AMF-UMOA/2023/400 | Mise en relation MFR ; **interdit** réception dépôts fonds/titres | Choix / diversification (SRC-056) |

La présentation AMF-UMOA des intervenants agréés interdit la confusion de catégorie (SRC-057) : Djamo Invest ≠ SGI ≠ banque ≠ EP.

---

## 6.2 Cadre France / UE — Lydia Solutions / Sumeria

### 6.2.1 Statut EME

Lydia Solutions est agréée et supervisée par l’**ACPR** en tant qu’**établissement de monnaie électronique** habilité aux services de paiement : CIB **17598**, REGAFI **62677**, SIREN 534 479 589 (SRC-005 ; fiche Regafi SRC-054, capture 11/12/2026).

| Capacité | Lecture prudente | Source |
|----------|------------------|--------|
| Émission de ME + services de paiement | **Directe** sous agrément EME | SRC-005 ; SRC-054 |
| AIS / PIS listés Regafi (dates affichées 17/06/2025) | Capacité enregistrée — modalités d’exercice à ne pas sur-interpréter | SRC-054 |
| Mandat d’**agent PSP** de **TINK AB** | Mentions légales : exercice PIS/AIS **via** partenaire pour certaines fonctions (ex. banques externes) | SRC-011 ; SRC-051 |

→ Coexistence possible entre inscription Regafi et recours à un agent : ne pas écrire « tout l’open banking est internalisé » ni « Lydia n’a aucun droit AIS/PIS ».

### 6.2.2 DSP2 en vigueur ; DSP3/PSR en surveillance

Cadre applicable aux services de paiement / SCA / open banking : Directive (UE) **2015/2366** (JO L 337, 23/12/2015) — SRC-036.  
Au **11/12/2026**, le paquet **DSP3/PSR** n’est pas encore formellement applicable ; vote plénier EP envisagé vers le **15/12/2026** — à re-vérifier (SRC-043).

Lydia Solutions publie des **API DSP2** (AIS, PIS, instruments de paiement carte) à destination des PSP agréés (SRC-058) — existence documentée d’une interface ; pas une mesure d’efficacité opérationnelle.

### 6.2.3 Protection des fonds et autres cadres

| Cadre | Application documentée | Source |
|-------|------------------------|--------|
| Cantonnement L.526-32 CMF | Fonds clients sur compte dédié (support) | SRC-035 |
| LCB-FT | EME assujetti (CMF L.561-2) | SRC-037 |
| RGPD | Responsable de traitement ; hébergement Google Cloud BE | SRC-011 |
| ORIAS / Bitpanda | ALPSI RTO | SRC-011 |
| Demande établissement de crédit | Presse ; **non obtenu** au 11/12/2026 (Regafi = EME) | G-R11 |

**FGDR :** certaines communications marketing Sumeria évoquent une garantie des dépôts. Pour un EME, la protection structurante documentée ici reste le **cantonnement** (L.526-32). Ne pas écrire que Sumeria bénéficie du régime FGDR « banque » sans source primaire qui articule explicitement les deux mécanismes.

---

## 6.3 Comparaison réglementaire → modèle

| | Djamo (UMOA) | Sumeria (France/UE) |
|-|--------------|---------------------|
| Statut paiement / ME cœur | EP (CI/SN) | EME (Lydia Solutions) |
| Émission ME | **Partenaire** (banque/EME) — Djamo distributeur | **Internalisée** sous agrément EME |
| Instrumentation carte | Schéma co-brandé / réseau Visa + partenaire émetteur | Offre cartes sous EME + réseaux |
| Crédit / épargne rémunérée | Hors EP → SFD (contrainte art. 8-1/2 + choix SFD) | Hors cœur EME documenté ; projet EC = surveillance presse |
| Open banking | Peu central dans les sources Djamo | Tink (agent) + API DSP2 + mentions Regafi AIS/PIS |
| Architecture observée | Fragmentée : EP, SFD, AA + partenaires ME/MM | Plus unifiée juridiquement (une EME) + partenaires tech/investissement |

**Implication pour l’hypothèse (formulation prudente) :**

1. La réglementation **contraint** (ex. art. 8-1/2) ou **autorise** (ex. émission ME par un EME).  
2. Elle **n’explique pas seule** les différences de modèles : s’y ajoutent le marché (MM vs digital saturé), les **choix** (SFD, Invest, Sumeria+, Bitpanda) et les leviers techno.  
3. La technologie (app, carte, API) opère **dans** ce cadre ; dire qu’elle « ne crée de la valeur que dans les limites du statut » serait trop absolu — mieux : son **périmètre de monétisation** est borné par ce que le statut et les partenariats permettent de facturer légalement.

---

## 6.4 Transition

Le chapitre 7 croise ces contraintes et choix avec les modèles (ch. 2), la techno (ch. 3) et les données financières (ch. 5) pour statuer sur l’hypothèse — sans réduire la régulation à une cause unique.
