# Djamo - Innovation technologique (Mohamed Ndiaye)

**Dernière mise à jour :** 2026-12-11  
**Règle :** Confirmé = documentation fiable · Déclaré = entreprise/store · Hypothèse = analyse explicite

| Thème | Confirmé | Déclaré | Hypothèse d'analyse | Source |
|-------|----------|---------|---------------------|--------|
| Application mobile | Oui - iOS/Android, compte + carte + transferts | Ouverture compte « en minutes », livraison carte Abidjan | Canal principal d’acquisition et de distribution | SRC-038 |
| Carte Visa virtuelle / physique | Oui (offre produit + CGU) | Sans contact NFC, retraits UEMOA, contrôle in-app | Tech carte = cœur de la proposition vs pure MM | SRC-002 ; SRC-039 |
| Notifications temps réel | - | Notifs à chaque paiement/retrait | Réduit friction / augmente confiance | SRC-039 |
| Contrôle carte (bloc/débloc, plafonds, online) | - | Depuis l’app « en un tap » | Automatisation self-care → baisse coût support | SRC-039 |
| Authentification | - | PIN, biométrie ; code temporaire ; 3D Secure | Sécurité perçue + conformité réseau Visa | SRC-038 ; SRC-039 |
| Certification sécurité | - | **PCI DSS** ; 3D Secure Visa | Nécessaire pour accepter/émettre flux carte | SRC-038 |
| Fonds clients | Confirmé cadre partenarial | Argent chez **banques partenaires** régulées BCEAO | Tech app + custody bancaire (pas full stack EME) | SRC-016 ; SRC-038 |
| KYC / identité | - | Parcours docs CNI/passeport etc. ; améliorations process store | Coût conformité + friction onboarding | SRC-040 |
| API Business | **Confirmé** docs publiques | Bearer token `at_…`, HTTPS obligatoire, header `X-company-Id` | Tech B2B = levier Djamo Business / marchands | SRC-041 |
| Intégrations MM / banques | Mécanismes tarifs documentés | Recharge MM, virement, cash banque | Interop = valeur + source de revenus (% ) | SRC-002 |
| Infrastructure cloud / stack | - | - | **Non documenté** - ne pas inventer | - |
| Détection fraude (algo) | - | « Multiples niveaux » générique | Probable mais non spécifié | SRC-038 |
| UX / note | - | Note app **4,7/5** (site) | Signal qualité perçue | SRC-030 |

---

## Ce que la tech change dans le modèle (P2 → P1)

1. **Distribution 100 % mobile** → CAC potentiellement plus bas qu’agence bancaire (hypothèse).
2. **Self-care carte** (blocage, plafonds, notifs) → baisse des tâches manuelles (hypothèse étayée par fonctionnalités déclarées).
3. **API Business** → monétisation B2B / merchants (confirmé existence API ; poids revenus NC).
4. **Interop MM** → la tech ne remplace pas Wave : elle **s’y connecte** (ponts tarifés).

## Lien hypothèse de recherche

Chez Djamo, la tech améliore surtout **l’accès et le contrôle** dans un environnement d’inclusion + MM. Elle ne suffit pas à internaliser l’émission de ME : le **partenariat bancaire** reste structurant.
