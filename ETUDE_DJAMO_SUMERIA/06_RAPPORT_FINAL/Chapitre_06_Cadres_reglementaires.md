# Chapitre 6 - Environnement réglementaire

**Responsable :** Samuel Ouattara  

Les libellés « CI/UMOA (EP) » et « France/UE (EME) » sont des **repères**, non des statuts présumés pour tout le catalogue. Chaque activité est rattachée à une entité, à un partenaire éventuel, et à un texte **en vigueur**.

## 6.1 Typologie des statuts (ne pas confondre)

| Statut | Rôle typique | Exemple dans l’étude |
|--------|--------------|----------------------|
| Établissement de paiement (EP) | Services de paiement / compte de paiement | Djamo CI, Djamo SN |
| Établissement de monnaie électronique (EME) | Émission de ME + services de paiement | Lydia Solutions |
| Banque | Intermédiation bancaire, dépôts | Partenaires (BGFI, Ecobank…) - pas Djamo / pas Lydia EME |
| SFD | Microfinance / crédit-épargne (cadre UMOA) | Djamo Finances |
| Apporteur d’affaires (AA) | Mise en relation | Djamo Invest |
| Distributeur de ME | Distribution sous responsabilité de l’émetteur | Djamo (cartes / ME) |
| Agent PSP / prestataire | Exécution de fonctions pour un agréé | Tink (pour certaines fonctions Sumeria) |

## 6.2 UMOA / Côte d’Ivoire - Djamo

### Établissements de paiement

Djamo Côte d’Ivoire SA : **EP.CI.005/2025**. Djamo Sénégal : **EP.SN.010/2025** (SRC-018). Cadre : Instruction BCEAO **n°001-01-2024** relative aux services de paiement (SRC-007).

### Article 8 - opérations interdites aux EP (champ d’application : les EP)

Il est interdit aux établissements de paiement notamment (extrait SRC-007 / G-R05) :

1. d’accorder du crédit ;  
2. de verser des intérêts, rémunération ou avantage sur les fonds d’un **compte de paiement** ;  
3. d’effectuer certains moyens de paiement cambiaires (chèque, lettre de change, billet à ordre, crédit documentaire) ;  
4. de recourir à des **distributeurs pour fournir des services de paiement** ;  
5. d’utiliser les fonds du compte de paiement pour des placements hors liste autorisée (avec ratios de placement).

**Conséquence :** crédit et épargne rémunérée **ne peuvent pas** être portés par l’EP.  
**Djamo Finances (SFD A-1-1/25-1)** est la voie **retenue** pour ces produits - contrainte + choix d’entreprise. L’étude **n’affirme pas** que le SFD soit la seule architecture juridiquement imaginable ; elle constate que c’est celle documentée.

**Point de vigilance :** l’art. 8-4 (distributeurs de *services de paiement*) ne doit pas être confondu avec le statut de **distributeur de monnaie électronique** sous l’Instruction **008-05-2015** (SRC-042).

### Monnaie électronique et cartes

Djamo = **distributeur** ; l’émetteur est une banque/EME partenaire (SRC-012). La CGU CI (SRC-017) emploie la formulation « sous la responsabilité de l’émetteur ou ECOBANK » : clause contractuelle à reproduire dans son contexte, **sans en déduire** qu’Ecobank est nécessairement l’émetteur légal de toutes les cartes Djamo. BCEAO (SRC-016) : BGFI×Djamo CI ; Ecobank SN×Djamo ; Ecobank CI×XPRESS. Écart avec la documentation commerciale CI : chapitre 1, SRC-062 et annexe B.

### Djamo Invest (AA)

Décision AMF-UMOA **AA/2023-04** (SRC-056) : mise en relation ; **sans** détention de fonds ou de titres pour compte de tiers. Périmètre étroit - ne pas lui attribuer une activité de gestion sous mandat ou de conservation.

### Matrice contrainte → offre

| Contrainte | Effet sur le modèle |
|------------|---------------------|
| Art. 8-1/2 | Crédit / intérêts hors EP |
| 008-05-2015 | Émission ME externalisable ; Djamo distributeur |
| Multi-agréments | Fragmentation juridique ; coûts de conformité multiples |
| LCB-FT / KYC | Friction onboarding ; coût de conformité (non chiffré) |

## 6.3 France / UE - Lydia Solutions (marque Sumeria)

### Obligations et capacités du statut EME

Lydia Solutions : EME ACPR, CIB **17598**, REGAFI **62677** (SRC-005 ; SRC-054). Le statut autorise notamment l’émission de monnaie électronique et la fourniture de services de paiement, dans le cadre du droit français/UE applicable. AIS/PIS figurent sur la fiche Regafi (SRC-054).

**Tink :** mentions légales documentent un mandat d’**agent PSP** de TINK AB pour certaines fonctions (SRC-011). Tink **n’est pas** titulaire des agréments de Lydia Solutions ; Lydia **n’externalise pas** pour autant l’intégralité de l’open banking. Ne pas confondre agent et établissement agréé.

### Protection des fonds ≠ garantie des dépôts bancaires

Les fonds des clients EME font l’objet d’un **cantonnement** (art. L.526-32 CMF - SRC-035, déclaré / cadre légal). Ce mécanisme de sauvegarde **n’est pas** assimilable à la garantie des dépôts du **FGDR** applicable aux banques. Les communications marketing évoquant une protection ne remplacent pas cette distinction juridique.

### DSP2 et DSP3/PSR

**Règle durable :** DSP2 (2015/2366) demeure le cadre applicable aux services de paiement UE **tant que** le paquet DSP3/PSR n’est pas adopté, publié au JOUE et entré en application (SRC-036).  
Adoption ≠ publication ≠ entrée en vigueur ≠ date d’application.

**Instantané au 11/12/2026 soir (SRC-043, re-vérifié) :** procédure 2023/0210(COD) toujours en *Awaiting Parliament 2nd reading* ; vote ECON le 01/12/2026 ; recommandation plénière A10-0322/2026 ; newsletter EP : approbation **prévue** le mardi 15/12/2026. Le vote n’avait **pas encore eu lieu** à la date du livrable. Calendrier ≠ applicabilité. Si la soutenance est postérieure, re-vérifier OEIL / JOUE en conservant la même règle.

### LCB-FT, RGPD, DORA

| Cadre | Lecture retenue | Limite |
|-------|-----------------|--------|
| **LCB-FT** | EME assujetti (CMF) - SRC-037 | Obligations ; pas de « score » de conformité mesuré ici |
| **RGPD** | Cadre applicable ; hébergement déclaré Google Cloud (Belgique) - SRC-011 | Une politique de confidentialité ou un lieu d’hébergement **ne prouve pas** à lui seul une conformité générale auditée |
| **DORA** (Règlement UE sur la résilience opérationnelle numérique) | Cité par le support Sumeria (SRC-035) comme cadre de résilience / risque tiers | **Déclaration entreprise** : PCA/PRA et gestion du risque prestataires informatiques sont cohérents avec DORA, mais l’étude n’a pas audit indépendant de conformité DORA |

## 6.4 Comparaison réglementaire → modèle

| | Djamo (UMOA) | Lydia Solutions (France/UE) |
|-|--------------|------------------------------|
| Statut cœur | EP | EME |
| Émission ME | Partenaire | Internalisée |
| Crédit / épargne rémunérée | SFD hors EP (voie retenue) | Hors cœur EME documenté |
| Open banking | Peu central documenté | Tink (agent) + droits AIS/PIS Regafi |
| Architecture | Fragmentée (EP/SFD/AA) | Une EME + partenaires tech |

La régulation **contraint** ou **autorise**. Elle n’explique pas seule les différences de modèles : marché et choix d’entreprise complètent le cadre. La technologie opère dans ce périmètre de monétisation légale - sans déterminisme.
