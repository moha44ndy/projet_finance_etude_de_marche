# Chapitre 6 — Cadres réglementaires

**Responsable :** Samuel Ouattara  

Les libellés « CI/UMOA (EP) » et « France/UE (EME) » sont des **repères**, non des statuts présumés pour tout le catalogue. Chaque activité est rattachée à une entité, à un partenaire éventuel, et à un texte **en vigueur**.

## 6.1 UMOA / Côte d’Ivoire — Djamo

### Établissements de paiement

Djamo Côte d’Ivoire SA : **EP.CI.005/2025**. Djamo Sénégal SARL : **EP.SN.010/2025** (SRC-018). L’Instruction **n°001-01-2024** encadre les services de paiement (SRC-007).

L’**article 8** interdit notamment aux EP : d’accorder du crédit ; de verser des intérêts ou avantages sur un compte de paiement ; certaines opérations cambiaires ; le recours à des distributeurs pour fournir des **services de paiement** ; et des placements hors liste autorisée (G-R05). L’art. 8-4 ne doit pas être confondu avec le statut de **distributeur de monnaie électronique** sous l’Instruction **008-05-2015** (SRC-042).

**Conséquence :** crédit et épargne rémunérée ne peuvent pas être portés par l’EP. Djamo Finances (SFD **A-1-1/25-1**, SRC-059) est la voie retenue — contrainte + choix. Djamo Invest (AA/2023-04, SRC-056) est un choix distinct, hors article 8.

### Monnaie électronique et cartes

Djamo = **distributeur** ; émetteur = banque/EME partenaire (SRC-012 ; SRC-017). BCEAO (SRC-016) : BGFI×Djamo CI ; Ecobank SN×Djamo ; Ecobank CI×XPRESS. Documentation commerciale CI (SRC-062) : écart signalé, non résolu (chapitre 1).

### Matrice contrainte → offre

| Contrainte | Effet sur le modèle |
|------------|---------------------|
| Art. 8-1/2 | Crédit / intérêts hors EP |
| 008-05-2015 | Émission ME externalisable ; Djamo distributeur |
| Multi-agréments | Fragmentation juridique ; coûts de conformité multiples |
| LCB-FT / KYC | Friction onboarding ; coût de conformité (non chiffré) |

## 6.2 France / UE — Lydia Solutions

### Statut EME

Lydia Solutions : EME ACPR, CIB **17598**, REGAFI **62677** (SRC-005 ; SRC-054). Capacité d’émission de ME et de services de paiement, y compris AIS/PIS listés. Mandat d’**agent PSP** de TINK AB pour certaines fonctions (SRC-011) : ne pas écrire que tout l’open banking est internalisé, ni qu’aucun droit AIS/PIS n’existe.

### DSP2 et DSP3/PSR

**Règle durable :** DSP2 (2015/2366) demeure le cadre applicable aux services de paiement UE **tant que** le paquet DSP3/PSR n’est pas adopté, publié au JOUE et entré en application (SRC-036). Un vote parlementaire, même intervenu, ne suffit pas à lui seul.

**Instantané au 11/12/2026 (SRC-043) :** procédure 2023/0210(COD) en deuxième lecture ; vote plénier alors prévu le 15/12/2026. Ce calendrier est un **fait de procédure à la date du rapport**, pas une clause d’applicabilité. Si la soutenance est postérieure, il suffit de re-vérifier le statut sur l’Observatoire EP / JOUE en conservant la même règle.

### Protection des fonds et autres cadres

Cantonnement L.526-32 (SRC-035) ; LCB-FT (SRC-037) ; RGPD / Google Cloud BE (SRC-011) ; ORIAS / Bitpanda (SRC-011). Les communications FGDR marketing ne sont pas assimilées au régime bancaire sans source primaire articulée. Projet établissement de crédit : presse ; non obtenu au 11/12/2026.

## 6.3 Comparaison réglementaire → modèle

| | Djamo (UMOA) | Lydia Solutions (France/UE) |
|-|--------------|------------------------------|
| Statut cœur | EP | EME |
| Émission ME | Partenaire | Internalisée (EME) |
| Crédit / épargne rémunérée | SFD hors EP | Hors cœur EME documenté |
| Open banking | Peu central documenté | Tink + API DSP2 |
| Architecture | Fragmentée (EP/SFD/AA) | Une EME + partenaires tech |

La régulation **contraint** ou **autorise**. Elle n’explique pas seule les différences de modèles : marché et choix d’entreprise complètent le cadre. La technologie opère dans ce périmètre de monétisation légale — sans déterminisme.
