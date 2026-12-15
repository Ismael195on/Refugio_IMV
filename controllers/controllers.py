# -*- coding: utf-8 -*-
# from odoo import http


# class RefugioImv(http.Controller):
#     @http.route('/refugio_imv/refugio_imv', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/refugio_imv/refugio_imv/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('refugio_imv.listing', {
#             'root': '/refugio_imv/refugio_imv',
#             'objects': http.request.env['refugio_imv.refugio_imv'].search([]),
#         })

#     @http.route('/refugio_imv/refugio_imv/objects/<model("refugio_imv.refugio_imv"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('refugio_imv.object', {
#             'object': obj
#         })

