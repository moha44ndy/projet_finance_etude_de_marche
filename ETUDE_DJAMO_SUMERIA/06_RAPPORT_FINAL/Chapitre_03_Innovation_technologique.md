# Chapitre 3 — Innovation technologique

**Lead :** Mohamed Ndiaye (technologie)  
**Statut :** Brouillon v1.1 — 2026-12-11 (passe critique techno)  
**Chaîne :** Technologie  

> Distinction systématique : **confirmé** (doc officielle) / **déclaré** (entreprise, stores) / **hypothèse d’analyse**.  
> Une brique produit ou une API **documentée** prouve une capacité. Elle ne prouve pas, à elle seule, une baisse de coûts, une hausse de productivité ou un gain de revenus.

---

## 3.1 Djamo — briques d’accès et d’interopérabilité

### Capacités documentées

| Brique | Statut | Ce que cela **démontre** | Ce que cela **ne démontre pas** | SRC |
|--------|--------|--------------------------|----------------------------------|-----|
| App iOS/Android | Confirmé | Canal digital de distribution | Efficacité vs agence (pas de KPI) | SRC-038 |
| Carte Visa virtuelle + physique | Confirmé (CGU) | Offre carte dans le parcours app | « Innovation » vs standard marché cartes | SRC-002 ; SRC-039 |
| Self-care (blocage, plafonds, notifs) | Déclaré | Fonctionnalités annoncées | Baisse du coût support | SRC-039 |
| PCI DSS / 3D Secure | Déclaré | Affirmation conformité réseau | Audit public consulté ici | SRC-038 |
| API Business (Bearer, HTTPS) | **Confirmé** docs | Capacité d’intégration B2B | Poids revenus / productivité marchands | SRC-041 |
| Ponts Mobile Money | Confirmé (tarifs) | Interop tarifée (mécanisme) | Volume / marge réelle des ponts | SRC-002 |
| Stack cloud | **NC** | — | Toute affirmation d’infra | G-T03 |

### Lecture

La tech Djamo **ne remplace pas** le Mobile Money : elle s’y **connecte** et y superpose un compte de paiement + interface carte. L’émission de ME reste chez le partenaire bancaire/EME (ch. 6). Les « différenciations » vs pure MM sont d’abord des **choix d’offre** rendus possibles par partenariats et app — pas des innovations techniquement démontrées au-delà du catalogue documenté.

---

## 3.2 Sumeria — compte, conformité et open banking

| Brique | Statut | Ce que cela **démontre** | Ce que cela **ne démontre pas** | SRC |
|--------|--------|--------------------------|----------------------------------|-----|
| App Sumeria | Confirmé | Canal compte mobile | Rétention / NPS mesurés | SRC-005 |
| IBAN (BIC LYDI) | Confirmé | Identifiant de paiement FR | « Innovation » — lié au statut EME | SRC-048 |
| Google Cloud (Belgique) | Confirmé mentions | Hébergement déclaré UE | Performance / coûts cloud | SRC-011 |
| TINK — banques externes | Confirmé support | Agrégation / initiation via partenaire | Internalisation complète de l’AIS/PIS | SRC-051 |
| API DSP2 | Confirmé | Interface publiée pour PSP | Usage effectif / volume | SRC-058 |
| SCA / appareil de confiance | Cadre DSP2 + déclaré | Conformité attendue + features support | Efficacité anti-fraude chiffrée | SRC-035 |
| Promon / Intrinsec | Déclaré | Prestataires nommés | Niveau de sécurité mesuré | SRC-035 |
| Cartes virtuelles / IBAN one-way | Déclaré | Features commerciales / sécurité perçue | Innovation technique propriétaire | SRC-035 |

### Lecture

Sur un marché français saturé, les briques documentées soutiennent surtout la **proposition de confiance** et l’**upsell** (Sumeria+, cartes) — **lecture de positionnement**, pas mesure d’impact. L’existence de Tink **contredit** l’affirmation « pas d’agrégation » (reçue puis écartée). IBAN et émission ME relèvent du **statut EME** autant que d’un choix techno isolé.

---

## 3.3 Comparaison : offre numérique ≠ preuve d’innovation

| Dimension | Djamo | Sumeria |
|-----------|-------|---------|
| Priorité observable | Accès + interop MM + carte | Compte EME + conformité + open banking |
| Dépendance externe | Banques/EME + rails MM | Cloud + Tink (+ Bitpanda) |
| Capacité B2B documentée | API Business | API DSP2 (PSP) |
| Limite | Stack interne NC ; beaucoup de déclaratif | Beaucoup de déclaratif sécurité |

**Lien hypothèse :** des capacités numériques **documentées** existent des deux côtés et **rendent opérables** des modèles différents. Affirmer qu’elles « créent » la valeur d’inclusion ou de monétisation reste une **contribution plausible** (offre → usage possible), pas une démonstration d’efficacité opérationnelle.

---

## 3.4 Transition

Le chapitre 4 formalise la création de valeur en séparant ce qui est documenté de ce qui est extrapolé.
