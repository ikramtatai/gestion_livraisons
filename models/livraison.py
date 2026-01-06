from odoo import models, fields

class LivraisonInterne(models.Model):
    _name = 'livraison.interne'
    _description = 'Livraison Interne'

    name = fields.Char(string='Référence', required=True, copy=False, readonly=True, default='Nouveau')
    demandeur = fields.Many2one('res.users', string='Demandeur', default=lambda self: self.env.user)
    date_livraison = fields.Date(string='Date de Livraison', default=fields.Date.context_today)
    departement_origine = fields.Char(string='Département Origine')
    departement_dest = fields.Char(string='Département Destination')
    etat = fields.Selection([
        ('brouillon', 'Brouillon'),
        ('en_cours', 'En cours'),
        ('livre', 'Livré'),
        ('annule', 'Annulé'),
    ], string='État', default='brouillon')
    notes = fields.Text(string='Articles à livrer')