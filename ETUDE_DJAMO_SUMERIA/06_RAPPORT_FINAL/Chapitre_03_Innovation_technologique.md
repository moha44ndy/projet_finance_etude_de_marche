# Chapitre 3 — Innovation technologique

**Responsable :** Samuel Ouattara  

Parler d’« innovation » chez Djamo et Sumeria, ce n’est pas dresser un inventaire de features. C’est demander ce que la technologie **rend possible** dans chaque marché, et ce qu’elle **ne prouve pas** encore. Le chapitre distingue donc trois niveaux : capacité documentée, valeur proposée, impact mesuré.

## 3.1 Grille de lecture

Pour chaque brique, trois questions :

1. Est-elle **confirmée** (document officiel), **déclarée** (entreprise / stores) ou seulement hypothétique ?  
2. Quelle **fonction** remplit-elle dans le modèle — acquisition, usage quotidien, monétisation, conformité ?  
3. Dispose-t-on d’un indicateur d’**impact** (rétention, coûts, revenus unitaires) ?

Dans presque tous les cas, la réponse à la troisième question est non. L’« innovation » désigne ici l’ensemble des dispositifs numériques qui rendent l’offre opérable — pas une rupture technique démontrée, ni un avantage concurrentiel chiffré.

## 3.2 Djamo — la tech comme articulation compte / carte / Mobile Money

Sur un marché où le Mobile Money domine, la différenciation de Djamo ne tient pas à une carte Visa « inédite ». Elle tient à l’articulation, dans un même parcours app, d’un **compte de paiement**, d’une **interface carte** et de **ponts tarifés** vers les rails MM (SRC-038 ; SRC-002 ; SRC-039).

Cette architecture a une lecture économique claire. L’app est le canal unique de distribution. Les ponts MM monétisent l’interopérabilité (commissions Free/Premium). Wave peut ainsi être à la fois **canal d’alimentation** et **rival** (SRC-028) : la technologie n’élimine pas l’écosystème concurrent, elle s’y branche et en tire des revenus d’usage.

Les contrôles déclarés — blocage, plafonds, notifications, biométrie, 3D Secure, PCI DSS (SRC-038 ; SRC-039) — soutiennent une proposition de confiance et de self-care. Ils ne démontrent ni une baisse du coût de support, ni un taux de fraude inférieur à celui des pairs. L’API Business (Bearer, HTTPS — SRC-041) confirme une capacité B2B ; son poids dans les revenus reste non public.

Ce qui manque est aussi informatif : stack cloud, architecture interne et algorithmes de fraude détaillés ne sont pas communiqués. L’émission de monnaie électronique, elle, n’est pas internalisée : elle reste chez le partenaire bancaire/EME (chapitre 6). La frontière techno/réglementaire est donc nette : Djamo digitalise la distribution et l’expérience ; il n’émet pas la ME.

## 3.3 Sumeria — la tech comme expérience de compte EME

Chez Sumeria / Lydia Solutions, le problème de marché n’est plus l’accès primaire aux paiements. La base est déjà digitalisée ; la concurrence (BoursoBank, Revolut, N26) est saturée. La technologie sert surtout une proposition de **compte quotidien** : app, IBAN français (BIC LYDI), rattachement à l’agrément EME CIB 17598 (SRC-005 ; SRC-048 ; SRC-054).

L’IBAN propre est autant une conséquence du **statut EME** qu’un choix produit. Sans ce statut, la même interface ne porterait pas la même promesse. Autrement dit, une part de ce qui apparaît comme « innovation produit » est en réalité une **capacité réglementaire rendue visible** dans l’UX.

L’open banking illustre le même principe. Mentions légales et support documentent Tink (agent PSP) pour l’agrégation et l’initiation, ainsi que des API DSP2 (SRC-011 ; SRC-051 ; SRC-058). Ces briques soutiennent une vue consolidée et une interopérabilité bancaire française. Elles n’indiquent ni volumes AIS/PIS, ni contribution au PNB. Cantonnement, SCA, partenaires déclarés (Promon, Intrinsec), cartes virtuelles et IBAN one-way (SRC-035) nourrissent surtout la proposition de confiance — sans mesure publique de rétention. L’hébergement déclaré chez Google Cloud (Belgique) s’inscrit dans le cadre RGPD (SRC-011).

## 3.4 Ce que la comparaison montre

| Dimension | Djamo | Sumeria / Lydia Solutions |
|-----------|-------|---------------------------|
| Priorité observable | Accès + interop MM + carte | Compte EME + conformité + open banking |
| Dépendance externe | Banques/EME + rails MM | Cloud + Tink (+ Bitpanda) |
| Capacité B2B documentée | API Business | API DSP2 |
| Ce que la tech « fait » | Brancher et monétiser l’écosystème MM | Rendre l’expérience de compte crédible et upsellable |
| Limite | Stack interne NC ; beaucoup de déclaratif | Beaucoup de déclaratif sécurité |

Les deux organisations mobilisent des briques comparables (app, carte, contrôles). Ce qui change, c’est **ce que le marché et le statut permettent de monétiser et d’internaliser**. Chez Djamo, la tech sert l’accès et l’interopérabilité ; chez Sumeria, l’expérience de compte et l’upsell. Dans les deux cas, la technologie est une condition de l’offre — pas une preuve d’efficacité économique.

## 3.5 Test partiel de l’hypothèse

| Niveau | Verdict |
|--------|---------|
| Capacité | Documentée, à des degrés variables |
| Valeur proposée | Différenciée selon l’environnement |
| Impact mesuré | Non établi |

La clause « efficacité opérationnelle » ne trouve aucun indicateur public de coût unitaire, de productivité ou de CAC/LTV. Elle est écartée du verdict positif. En revanche, le lien techno → expérience (au niveau de l’offre) et techno → développement commercial (via les mécanismes qu’elle rend opérables) reste plausible — sous réserve du modèle et de la régulation (chapitres 4, 5 et 7).
