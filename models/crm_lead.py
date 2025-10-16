# -*- coding: utf-8 -*-
from odoo import models, fields, api


class CrmLead(models.Model):
    _inherit = 'crm.lead'
    
    call_log_ids = fields.One2many(
        'call.log',
        'lead_id',
        string='Call Logs'
    )
    
    call_log_count = fields.Integer(
        string='Call Logs Count',
        compute='_compute_call_log_count'
    )
    
    total_call_duration = fields.Float(
        string='Total Call Duration (minutes)',
        compute='_compute_total_call_duration',
        help='Total duration of all completed calls in minutes'
    )
    
    last_call_date = fields.Datetime(
        string='Last Call Date',
        compute='_compute_last_call_date'
    )
    
    ongoing_call_id = fields.Many2one(
        'call.log',
        string='Ongoing Call',
        compute='_compute_ongoing_call'
    )
    
    has_ongoing_call = fields.Boolean(
        string='Has Ongoing Call',
        compute='_compute_ongoing_call'
    )
    
    @api.depends('call_log_ids')
    def _compute_call_log_count(self):
        for record in self:
            record.call_log_count = len(record.call_log_ids)
    
    @api.depends('call_log_ids.duration', 'call_log_ids.state')
    def _compute_total_call_duration(self):
        for record in self:
            completed_calls = record.call_log_ids.filtered(lambda c: c.state == 'completed')
            record.total_call_duration = sum(completed_calls.mapped('duration'))
    
    @api.depends('call_log_ids.start_time')
    def _compute_last_call_date(self):
        for record in self:
            if record.call_log_ids:
                record.last_call_date = max(record.call_log_ids.mapped('start_time'))
            else:
                record.last_call_date = False
    
    @api.depends('call_log_ids.state')
    def _compute_ongoing_call(self):
        for record in self:
            ongoing_call = record.call_log_ids.filtered(lambda c: c.state == 'ongoing')
            if ongoing_call:
                record.ongoing_call_id = ongoing_call[0]
                record.has_ongoing_call = True
            else:
                record.ongoing_call_id = False
                record.has_ongoing_call = False
    
    def action_start_call(self):
        """Start a new call"""
        # End any ongoing calls first
        ongoing_calls = self.call_log_ids.filtered(lambda c: c.state == 'ongoing')
        for call in ongoing_calls:
            call.action_end_call()
        
        # Create new call log
        call_log = self.env['call.log'].create({
            'lead_id': self.id,
            'phone': self.phone or self.mobile,
            'call_type': 'outbound',
            'start_time': fields.Datetime.now(),
            'state': 'ongoing'
        })
        
        # Return action to open call timer wizard
        return {
            'type': 'ir.actions.act_window',
            'name': 'Call Timer',
            'res_model': 'call.timer.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_call_log_id': call_log.id,
                'default_lead_id': self.id,
            }
        }
    
    def action_view_call_logs(self):
        """Open call logs for this lead"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Call Logs',
            'res_model': 'call.log',
            'view_mode': 'tree,form',
            'domain': [('lead_id', '=', self.id)],
            'context': {
                'default_lead_id': self.id,
                'default_phone': self.phone or self.mobile,
            }
        }
    
    def get_call_duration_display(self):
        """Get formatted total call duration"""
        if self.total_call_duration > 0:
            hours = int(self.total_call_duration // 60)
            minutes = int(self.total_call_duration % 60)
            if hours > 0:
                return f"{hours}h {minutes}m"
            else:
                return f"{minutes}m"
        return "0m"