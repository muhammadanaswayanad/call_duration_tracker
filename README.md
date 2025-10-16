# Call Duration Tracker

A comprehensive Odoo 17 module for manual call duration tracking with timer functionality in CRM leads.

## Features

### ⏱️ Manual Call Timer
- **Start Call Button**: Initiate call timer directly from lead form
- **Real-time Duration Display**: Live timer showing current call duration
- **End Call Functionality**: Stop timer and automatically calculate duration
- **Cancel Call Option**: Cancel ongoing calls if needed

### 📊 Call Logging
- **Comprehensive Call Records**: Store start time, end time, duration, and notes
- **Call Types**: Track inbound/outbound calls
- **Call States**: Ongoing, Completed, Cancelled
- **User Tracking**: Automatic user assignment for call ownership

### 🎯 CRM Integration
- **Smart Buttons**: Quick access to call logs from lead form
- **Call Statistics**: Total call duration and call count display
- **Ongoing Call Indicators**: Visual indicators for active calls
- **Enhanced Views**: Additional call information in tree and kanban views

### 📱 User Interface
- **Timer Wizard**: Dedicated popup for call timing with large display
- **Call History**: Comprehensive call log management
- **Search & Filters**: Advanced filtering by date, state, user, etc.
- **Visual Indicators**: Color-coded call states and animations

## Installation

1. Copy the `call_duration_tracker` folder to your Odoo addons directory
2. Update your addons list: Settings → Apps → Update Apps List
3. Search for "Call Duration Tracker" and install
4. The module will automatically extend CRM functionality

## Usage

### Starting a Call
1. Open any lead/opportunity form
2. Click "Start Call" button in the header
3. Call timer wizard opens with live duration display
4. Add call notes as needed
5. Click "End Call" when finished

### Viewing Call History
1. Use the "Calls" smart button on any lead form
2. Access CRM → Call Logs menu for all calls
3. Filter by date ranges, users, or call states
4. Export call data for reporting

### Call States
- **Ongoing**: Call in progress (shows live timer)
- **Completed**: Successfully finished call
- **Cancelled**: Call was cancelled or interrupted

## Technical Details

### Models
- `call.log`: Main call logging model
- `crm.lead`: Extended with call tracking fields
- `call.timer.wizard`: Timer interface wizard

### Security
- Sales User: Create, read, write own call logs
- Sales Manager: Full access to all call logs
- System Admin: Complete administrative access

### Views
- Enhanced lead forms with call buttons
- Call log tree, form, and search views
- Timer wizard with real-time updates
- Kanban indicators for ongoing calls

## Customization

The module is designed to be easily customizable:
- Add custom fields to call logs
- Modify timer display and behavior
- Integrate with phone systems
- Add automatic call logging
- Custom reporting and analytics

## Support

For support and customization requests, please contact your system administrator or the module author.

## Version History

### v17.0.1.0.0
- Initial release
- Manual timer functionality
- Basic call logging
- CRM integration
- Smart buttons and indicators