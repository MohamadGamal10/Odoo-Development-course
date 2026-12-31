from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Property(models.Model):
    _name = "property"

    name = fields.Char(required=True, default="New", size=14)
    description = fields.Text()
    postcode = fields.Char(required=1)
    date_availablility = fields.Date()
    expected_price = fields.Float(digits=(0, 5))
    selling_price = fields.Float()
    bedrooms = fields.Integer()
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    owner_id =fields.Many2one("owner", string="Owner")
    tag_ids = fields.Many2many("tag", string="Tags")
    garden_orientation = fields.Selection([
        ("north", "North"),
        ("south", "South"),
        ("east", "East"),
        ("west", "West"),
    ], default="north")

    # validation
    _sql_constraints = [
        ('unique_name', 'unique("name")', 'This name is exist!'),
    ]

    # validation
    @api.constrains('bedrooms')
    def _check_bedrooms_greater_zero(self):
        for record in self:
            if record.bedrooms <= 0:
                print("Bedrooms must be greater than 0")
                raise ValidationError("Bedrooms must be greater than 0")


    # override Crud operation

    # Create
    @api.model_create_multi
    def create(self, vals_list):
        res = super(Property, self).create(vals_list)

        # logic
        print("inside create method")

        return res

    # Read
    @api.model
    def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
        res = super(Property, self)._search(domain, offset=0, limit=None, order=None, access_rights_uid=None)

        # logic
        print("inside Read method")

        return res

    # Update
    def _write(self, vals_list):
        res = super(Property, self)._write(vals_list)

        # logic
        print("inside Update method")

        return res

    # Delete
    def unlink(self):
        res = super(Property, self).unlink()

        # logic
        print("inside Delete method")

        return res