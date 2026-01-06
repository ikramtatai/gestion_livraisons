{
    'name': 'Gestion des Livraisons Internes',
    'version': '1.0',
    'category': 'Operations',
    'summary': 'Gérer les transferts de colis entre départements',
    'author': 'Votre Nom',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/livraison_views.xml',
    ],
    'installable': True,
    'application': True,
}