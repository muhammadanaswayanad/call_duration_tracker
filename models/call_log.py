# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime, timedelta


class CallLog(models.Model):
    _name = 'call.log'
    _description = 'Call Log'
    _order = 'start_time desc'
    _rec_name = 'display_name'

    lead_id = fields.Many2one(
        'crm.lead',
        string='Lead/Opportunity',
        required=True,
        ondelete='cascade',
        index=True
    )
    
    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        default=lambda self: self.env.user,
        index=True
    )
    
    start_time = fields.Datetime(
        string='Start Time',
        required=True,
        default=fields.Datetime.now
    )
    
    end_time = fields.Datetime(
        string='End Time'
    )
    
    duration = fields.Float(
        string='Duration (minutes)',
        compute='_compute_duration',
        store=True,
        help='Call duration in minutes'
    )
    
    duration_display = fields.Char(
        string='Duration',
        compute='_compute_duration_display',
        help='Call duration in HH:MM:SS format'
    )
    
    state = fields.Selection([
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], string='State', default='ongoing', required=True)
    
    notes = fields.Text(
        string='Call Notes',
        help='Notes about the call'
    )
    
    phone = fields.Char(
        string='Phone Number',
        help='Phone number dialed'
    )
    
    call_type = fields.Selection([
        ('outbound', 'Outbound'),
        ('inbound', 'Inbound')
    ], string='Call Type', default='outbound')
    
    display_name = fields.Char(
        string='Display Name',
        compute='_compute_display_name'
    )
    
    @api.depends('start_time', 'end_time')
    def _compute_duration(self):
        for record in self:
            if record.start_time and record.end_time:
                delta = record.end_time - record.start_time
                record.duration = delta.total_seconds() / 60.0  # Convert to minutes
            else:
                record.duration = 0.0
    
    @api.depends('duration')
    def _compute_duration_display(self):
        for record in self:
            if record.duration > 0:
                hours = int(record.duration // 60)
                minutes = int(record.duration % 60)
                seconds = int((record.duration % 1) * 60)
                record.duration_display = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            else:
                record.duration_display = "00:00:00"
    
    @api.depends('lead_id', 'start_time', 'state')
    def _compute_display_name(self):
        for record in self:
            if record.lead_id:
                start_time_str = record.start_time.strftime('%Y-%m-%d %H:%M') if record.start_time else ''
                record.display_name = f"{record.lead_id.name} - {start_time_str} ({record.state})"
            else:
                record.display_name = f"Call Log - {record.id}"
    
    def action_start_call(self):
        """Start the call timer"""
        self.write({
            'start_time': fields.Datetime.now(),
            'state': 'ongoing'
        })
        return True
    
    def action_end_call(self):
        """End the call timer"""
        self.write({
            'end_time': fields.Datetime.now(),
            'state': 'completed'
        })
        return True
    
    def action_cancel_call(self):
        """Cancel the call"""
        self.write({
            'state': 'cancelled',
            'end_time': fields.Datetime.now()
        })
        return True
    
    @api.model
    def create_call_log(self, lead_id, phone=None, call_type='outbound'):
        """Create a new call log and return its ID"""
        values = {
            'lead_id': lead_id,
            'phone': phone,
            'call_type': call_type,
            'start_time': fields.Datetime.now(),
            'state': 'ongoing'
        }
        call_log = self.create(values)
        return call_log.id