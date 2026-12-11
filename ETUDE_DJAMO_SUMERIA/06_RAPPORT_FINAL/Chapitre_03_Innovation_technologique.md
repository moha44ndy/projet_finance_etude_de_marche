# Chapitre 3 - Innovation technologique

**Responsable :** Mohamed Ndiaye  

## 3.1 Ce que « innovation » désigne ici

![Trois niveaux d’analyse technologique](figures/04_niveaux_preuve.png)

L’étude ne confond pas :

| Notion | Signification |
|--------|----------------|
| **Numérisation** | Passage d’un service financier sur interface mobile |
| **Fonctionnalité documentée** | Capacité décrite dans une source identifiable |
| **Usage effectif démontré** | Preuve d’adoption / volumes d’usage de la fonction |
| **Innovation à impact** | Effet mesuré sur coûts, fraude, productivité, rétention |

Sans données d’usage ou d’impact, une fonctionnalité reste au stade **documenté** (confirmé ou déclaré) - pas au stade **démontré comme amélioration effective**.

## 3.2 Djamo - fonctionnalités documentées

| Fonctionnalité | Statut de preuve | Rôle dans le modèle | Source |
|----------------|------------------|---------------------|--------|
| App iOS/Android | Déclaré / stores + offre | Canal unique de distribution | SRC-038 |
| Cartes Visa virtuelles et physiques | CGU / offre | Interface compte-carte | SRC-002 ; SRC-039 |
| Notifications | Déclaré | Self-care / alerte | SRC-038 ; SRC-039 |
| Blocage / gestion de carte, plafonds | Déclaré | Contrôle utilisateur | SRC-038 ; SRC-039 |
| Authentification / biométrie / 3D Secure | Déclaré | Sécurité affichée | SRC-038 ; SRC-039 |
| PCI DSS | Déclaré entreprise | Confiance | SRC-038 |
| Ponts Mobile Money tarifés | Contractuel (CGU) | Monétisation interop | SRC-002 |
| API Djamo Business | Doc publique (Bearer, HTTPS) | Capacité B2B | SRC-041 |

**Usage effectif** (taux d’activation carte, part des flux via API, etc.) : **non publié**.  
**Stack cloud / algorithmes de fraude détaillés :** non communiqués - aucune invention.

Lecture économique : la différenciation ne tient pas à une carte « inédite », mais à l’articulation **compte + carte + ponts MM** dans un même parcours. Wave peut être canal et rival (SRC-028). L’émission de ME reste chez le partenaire (chapitre 6).

## 3.3 Sumeria / Lydia Solutions - fonctionnalités documentées

| Fonctionnalité | Statut de preuve | Rôle dans le modèle | Source |
|----------------|------------------|---------------------|--------|
| App Sumeria | Offre / support | Canal compte quotidien | SRC-048 |
| IBAN français (BIC LYDI) | Officiel / offre | Proposition compte | SRC-048 ; SRC-054 |
| Cartes Basique / Standard / Noire | Annexe tarifaire | Upsell | SRC-014 |
| Gestion autonome (plafonds, virtuelles, IBAN one-way) | Support | Self-care / confiance | SRC-035 |
| Agrégation / initiation (open banking) | Mentions + support | Vue consolidée | SRC-011 ; SRC-051 |
| API DSP2 | Publiée / déclarée | Interop bancaire | SRC-058 |
| Cantonnement, SCA | Cadre + déclaré | Conformité / confiance | SRC-035 |
| Promon, Intrinsec | Déclaré | Sécurité affichée | SRC-035 |

### Rôle de Tink

Tink intervient comme **agent PSP** pour certaines fonctions d’agrégation / initiation (SRC-011). Les agréments EME et les droits listés sur Regafi appartiennent à **Lydia Solutions** (SRC-054). Ne pas attribuer à Tink les autorisations de Lydia, ni écrire que tout l’open banking est externalisé.

## 3.4 Sécurité : déclaration ≠ certification indépendante vérifiée ici

| Élément | Ce que l’étude peut dire | Ce qu’elle ne dit pas |
|---------|--------------------------|------------------------|
| PCI DSS, 3DS, biométrie (Djamo) ; Promon / Intrinsec / PCI DSS (Sumeria, SRC-035) | Déclarés entreprise | Certification ou audit indépendant consulté par les auteurs |
| Promon, Intrinsec, DORA (Sumeria) | Cités par le support | Conformité DORA auditée |
| Cantonnement L.526-32 | Cadre légal EME + déclaré | Preuve opérationnelle fichier par fichier |

Aucune affirmation de réduction de fraude, de coûts ou de productivité n’est formulée sans indicateur public.

## 3.5 Comparaison

| Dimension | Djamo | Sumeria / Lydia Solutions |
|-----------|-------|---------------------------|
| Priorité observable | Accès + interop MM + carte | Compte EME + conformité + open banking |
| Dépendance externe | Banques/EME + rails MM | Cloud + Tink (+ Bitpanda) |
| Capacité B2B documentée | API Business | API DSP2 |
| Usage effectif des features | Non démontré publiquement | Non démontré publiquement |

## 3.6 Lien à la problématique

Au niveau des **capacités**, la technologie transforme la façon dont l’offre est distribuée et contrôlée. Au niveau de l’**impact mesuré**, les sources publiques ne permettent pas de conclure. La clause « efficacité opérationnelle » de l’hypothèse reste donc non démontrée.
