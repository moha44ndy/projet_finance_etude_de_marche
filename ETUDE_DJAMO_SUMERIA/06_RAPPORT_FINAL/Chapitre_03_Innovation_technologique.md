# Chapitre 3 — Innovation technologique

**Responsable :** Samuel Ouattara  

Ce chapitre décrit des **capacités** documentées et la **valeur qu’elles proposent**. Il ne conclut pas à des gains mesurés de productivité, de revenus ou de rétention.

## 3.1 Cadre d’analyse

Trois questions guident la lecture :

1. Quelle brique est **confirmée** (document officiel), **déclarée** (entreprise / stores) ou **hypothétique** ?  
2. Quelle **fonction** cette brique remplit-elle dans le modèle (acquisition, usage, monétisation, conformité) ?  
3. Dispose-t-on d’un indicateur d’**impact** ? Dans presque tous les cas : non.

L’expression « innovation technologique » désigne ici l’ensemble des dispositifs numériques qui rendent l’offre opérable. Elle n’implique pas, à elle seule, une rupture technique démontrée ni un avantage concurrentiel chiffré.

## 3.2 Djamo — capacités et rôle dans le modèle

### Canal et produit

L’application iOS/Android est le canal unique de distribution du compte de paiement, de l’interface carte et des transferts (SRC-038). Les cartes Visa virtuelles et physiques sont documentées dans les CGU et l’offre produit (SRC-002 ; SRC-039). Ces éléments constituent le cœur de la différenciation par rapport à une offre Mobile Money pure : non pas parce que la carte serait techniquement inédite, mais parce qu’elle articule **compte + carte + ponts MM** dans un même parcours.

### Contrôle, sécurité, conformité affichée

Blocage de carte, plafonds, notifications, biométrie et 3D Secure sont **déclarés** (SRC-038 ; SRC-039). La certification PCI DSS est également déclarée. Ces briques soutiennent une **proposition de confiance et de self-care**. Elles ne démontrent pas une baisse du coût de support ni un taux de fraude inférieur à celui des pairs.

### Interopérabilité Mobile Money

Les ponts tarifés vers et depuis le Mobile Money (SRC-002) sont une capacité structurante du modèle. Techniquement, Djamo **s’interface** avec des rails externes ; stratégiquement, le concurrent Wave peut être à la fois canal d’alimentation et rival (SRC-028). La tech ne remplace pas le Mobile Money : elle le monétise et le relie à une interface compte/carte.

### API Business

La documentation publique de l’API (Bearer, HTTPS, en-tête société) **confirme** une capacité d’intégration B2B (SRC-041). Existence ≠ chiffre d’affaires marchand. Le poids de ce canal dans les revenus reste non public.

### Ce qui n’est pas documenté

Stack cloud, architecture interne, algorithmes de fraude détaillés : **non communiqués**. Aucune affirmation n’est formulée à ce sujet. L’émission de monnaie électronique n’est pas internalisée : elle reste chez le partenaire bancaire/EME (chapitre 6).

## 3.3 Sumeria / Lydia Solutions — capacités et rôle dans le modèle

### Compte EME et IBAN

L’application Sumeria, l’IBAN français (BIC LYDI) et le rattachement à l’agrément EME (CIB 17598) sont documentés (SRC-005 ; SRC-048 ; SRC-054). L’IBAN propre est autant une conséquence du **statut** qu’un choix produit. Il autorise une proposition de « compte quotidien » que le statut de simple agent de paiement ne permettrait pas de la même façon.

### Open banking

Mentions légales et support documentent le recours à **Tink** (agent PSP) pour l’agrégation et l’initiation, ainsi que la publication d’API DSP2 (SRC-011 ; SRC-051 ; SRC-058). Ces capacités soutiennent une proposition de vue consolidée et d’interopérabilité bancaire française. Elles n’indiquent ni volumes d’usage AIS/PIS, ni contribution au PNB.

### Sécurité et confiance

Cantonnement, SCA, partenaires déclarés (Promon, Intrinsec), cartes virtuelles et IBAN one-way relèvent du support et des mentions (SRC-035). Sur un marché saturé, ces éléments servent surtout la **proposition de confiance** et la rétention potentielle — sans mesure de rétention dans les sources publiques. L’hébergement déclaré chez Google Cloud (Belgique) s’inscrit dans le cadre RGPD (SRC-011).

## 3.4 Comparaison

| Dimension | Djamo | Sumeria / Lydia Solutions |
|-----------|-------|---------------------------|
| Priorité observable | Accès + interop MM + carte | Compte EME + conformité + open banking |
| Dépendance externe | Banques/EME + rails MM | Cloud + Tink (+ Bitpanda) |
| Capacité B2B documentée | API Business | API DSP2 |
| Limite | Stack interne NC ; beaucoup de déclaratif | Beaucoup de déclaratif sécurité |

Les deux organisations mobilisent des briques numériques comparables (app, carte, contrôles). Ce qui change, c’est **ce que le marché et le statut permettent de monétiser et d’internaliser**. Chez Djamo, la tech sert surtout l’accès et l’interopérabilité ; chez Sumeria, l’expérience de compte et l’upsell sur base déjà digitalisée.

## 3.5 Lien avec l’hypothèse

| Niveau | Verdict |
|--------|---------|
| Capacité | Documentée, à des degrés variables |
| Valeur proposée | Différenciée selon l’environnement |
| Impact mesuré | **Non établi** |

La clause « efficacité opérationnelle » de l’hypothèse ne trouve **aucun** indicateur public de coût unitaire, productivité ou CAC/LTV. Elle est donc écartée du verdict positif (chapitres 7 et conclusion).
