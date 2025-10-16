# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime, timedelta


class CallTimerWizard(models.TransientModel):
    _name = 'call.timer.wizard'
    _description = 'Call Timer Wizard'
    
    call_log_id = fields.Many2one(
        'call.log',
        string='Call Log',
        required=True
    )
    
    lead_id = fields.Many2one(
        'crm.lead',
        string='Lead/Opportunity',
        related='call_log_id.lead_id',
        readonly=True
    )
    
    lead_name = fields.Char(
        string='Lead Name',
        related='lead_id.name',
        readonly=True
    )
    
    phone = fields.Char(
        string='Phone',
        related='call_log_id.phone',
        readonly=True
    )
    
    start_time = fields.Datetime(
        string='Start Time',
        related='call_log_id.start_time',
        readonly=True
    )
    
    current_duration = fields.Char(
        string='Current Duration',
        compute='_compute_current_duration'
    )
    
    state = fields.Selection(
        related='call_log_id.state',
        readonly=True
    )
    
    notes = fields.Text(
        string='Call Notes',
        help='Notes about this call'
    )
    
    @api.depends('call_log_id.start_time')
    def _compute_current_duration(self):
        for record in self:
            if record.call_log_id and record.call_log_id.start_time and record.state == 'ongoing':
                now = fields.Datetime.now()
                delta = now - record.call_log_id.start_time
                total_seconds = int(delta.total_seconds())
                hours = total_seconds // 3600
                minutes = (total_seconds % 3600) // 60
                seconds = total_seconds % 60
                record.current_duration = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            else:
                record.current_duration = "00:00:00"
    
    @api.model
    def get_live_duration(self, call_log_id):
        """Get live duration for a specific call log"""
        call_log = self.env['call.log'].browse(call_log_id)
        if call_log and call_log.start_time and call_log.state == 'ongoing':
            now = fields.Datetime.now()
            delta = now - call_log.start_time
            total_seconds = int(delta.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            seconds = total_seconds % 60
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        return "00:00:00"
    
    def action_end_call(self):
        """End the call and close wizard"""
        if self.call_log_id:
            self.call_log_id.write({
                'end_time': fields.Datetime.now(),
                'state': 'completed',
                'notes': self.notes
            })
        return {'type': 'ir.actions.act_window_close'}
    
    def action_cancel_call(self):
        """Cancel the call and close wizard"""
        if self.call_log_id:
            self.call_log_id.write({
                'end_time': fields.Datetime.now(),
                'state': 'cancelled',
                'notes': self.notes
            })
        return {'type': 'ir.actions.act_window_close'}
    
    def action_refresh_duration(self):
        """Refresh the duration display"""
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'call.timer.wizard',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }