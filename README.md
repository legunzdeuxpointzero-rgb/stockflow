# StockFlow — ERP de gestion commerciale

Application Django pour la gestion d'une boutique de maillots, vêtements, chaussures et sacs :
produits, stock, ventes, clients, fournisseurs, dépenses, bénéfices, tableau de bord.

## Fonctionnalités implémentées

- **Authentification & rôles** : Administrateur, Caissier, Gestionnaire de stock, Comptable (modèle `User` personnalisé)
- **Produits** : catégories, marques, fiches produit (taille, couleur, sexe, prix, code-barres, référence), recherche instantanée
- **Stock** : mouvements (entrée, sortie, ajustement, retour) avec mise à jour automatique de la quantité, alertes de stock faible
- **Ventes** : facture multi-articles, calcul automatique du sous-total, réduction, total et **bénéfice** ; décrémentation automatique du stock à chaque vente ; numéro de facture auto-généré
- **Clients** : historique des achats, montant total dépensé
- **Fournisseurs** : coordonnées, produits associés
- **Dépenses** : catégorisées (transport, loyer, salaire...), liées à un employé
- **Tableau de bord** : CA du jour/mois, nombre de ventes, stock total, alertes rupture, dépenses du mois, bénéfice brut et net, graphique des ventes (7 jours) et répartition des dépenses (Chart.js), top produits vendus
- **Admin Django** : gestion complète en back-office (`/admin/`)

## Ce qui reste à développer (voir cahier des charges)

Le cahier des charges original est très ambitieux (18 sections). Cette base couvre le cœur métier
(produits → stock → ventes → dépenses → bénéfices → dashboard). Pistes d'extension, listées par
ordre de priorité logique :

1. **Facturation PDF avec QR code** (via `weasyprint` ou `reportlab`)
2. **Rapports exportables** PDF / Excel / CSV (via `openpyxl`, `reportlab`)
3. **Scanner de codes-barres** côté caissier (lib JS type `quagga.js` + champ code-barres déjà présent)
4. **API REST** avec Django REST Framework pour une future app mobile
5. **Gestion multi-boutiques** (ajouter un modèle `Store` et un `ForeignKey` sur `Product`/`Sale`)
6. **Journal d'audit** des actions utilisateurs (`django-simple-history` ou signal-based logging)
7. **Sauvegarde automatique** de la base (cron + `pg_dump`, ou service managé si hébergé sur Render)
8. **Import/export produits via Excel** (`openpyxl`)
9. **Paiement mobile money / carte** : au-delà du simple champ actuel, intégrer une passerelle réelle si besoin
10. **Permissions fines par rôle** : actuellement tous les utilisateurs connectés ont accès à tout ;
    il faut ajouter des `@user_passes_test` ou des `PermissionRequiredMixin` selon `user.role`
    (ex. un Caissier ne devrait voir que `sales`, un Comptable que `expenses`/`reports`)

## Installation locale

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Accès :
- Application : http://127.0.0.1:8000/
- Back-office admin : http://127.0.0.1:8000/admin/

## Structure du projet

```
stockflow/
├── config/          # Réglages Django, urls racine
├── accounts/        # Utilisateur personnalisé + rôles
├── products/        # Catégories, marques, produits
├── inventory/       # Mouvements de stock (entrées/sorties/ajustements)
├── suppliers/       # Fournisseurs
├── customers/       # Clients
├── sales/           # Ventes, articles vendus, facture, bénéfice
├── expenses/        # Dépenses et catégories de dépenses
├── dashboard/        # Tableau de bord (KPIs, graphiques)
├── templates/        # Templates HTML (Bootstrap 5 + Chart.js)
└── requirements.txt
```

## Déploiement (Render + PostgreSQL)

1. Créer une base PostgreSQL sur Render, récupérer l'URL `DATABASE_URL`
2. Définir les variables d'environnement sur le service web :
   - `DJANGO_SECRET_KEY`
   - `DJANGO_DEBUG=False`
   - `DJANGO_ALLOWED_HOSTS=votre-app.onrender.com`
   - `DATABASE_URL=postgres://...`
3. Build command : `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
4. Start command : `gunicorn config.wsgi`

## Modèle de calcul du bénéfice (conforme au cahier des charges)

Pour chaque article vendu :
```
Bénéfice article = (Prix de vente − Prix d'achat) × Quantité
Bénéfice vente    = Σ(Bénéfice article) − Réduction
Bénéfice net (mois) = Σ(Bénéfice vente) − Σ(Dépenses du mois)
```
Ce calcul est automatique et testé (ex. 2 maillots à 15 000 FCFA avec 2 000 FCFA de réduction
→ Total 28 000 FCFA, Bénéfice 12 000 FCFA).
