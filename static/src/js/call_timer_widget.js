// Simple Call Timer Auto-Update for Odoo 17
// This script automatically updates call timer displays in wizard dialogs

(function () {
    'use strict';

    // Call Timer Auto Update Class
    function CallTimerAutoUpdate() {
        this.interval = null;
        this.startTime = null;
        this.isRunning = false;
    }

    CallTimerAutoUpdate.prototype.initialize = function () {
        console.log('Initializing Call Timer Auto Update');

        // Wait for form to be fully rendered
        var self = this;
        setTimeout(function () {
            self.findStartTimeAndStart();
        }, 1000);
    };

    CallTimerAutoUpdate.prototype.findStartTimeAndStart = function () {
        var self = this;

        // Try to find the start time from the form
        var startTimeInput = document.querySelector('input[name="start_time"]') ||
            document.querySelector('[name="start_time"] input') ||
            document.querySelector('.o_field_widget[name="start_time"] input');

        if (startTimeInput && startTimeInput.value) {
            try {
                this.startTime = new Date(startTimeInput.value);
                console.log('Found start time:', this.startTime);
                this.startTimer();
            } catch (e) {
                console.error('Error parsing start time:', e);
                // Retry in 2 seconds
                setTimeout(function () {
                    self.findStartTimeAndStart();
                }, 2000);
            }
        } else {
            console.log('Start time not found, retrying...');
            // Retry in 2 seconds
            setTimeout(function () {
                self.findStartTimeAndStart();
            }, 2000);
        }
    };

    CallTimerAutoUpdate.prototype.startTimer = function () {
        if (this.interval) {
            clearInterval(this.interval);
        }

        this.isRunning = true;
        console.log('Starting timer interval');

        // Update immediately
        this.updateDisplay();

        // Then update every second
        var self = this;
        this.interval = setInterval(function () {
            self.updateDisplay();
        }, 1000);
    };

    CallTimerAutoUpdate.prototype.updateDisplay = function () {
        if (!this.startTime || !this.isRunning) {
            return;
        }

        var now = new Date();
        var diff = Math.floor((now - this.startTime) / 1000);

        if (diff < 0) {
            return; // Invalid time difference
        }

        var hours = Math.floor(diff / 3600);
        var minutes = Math.floor((diff % 3600) / 60);
        var seconds = diff % 60;

        var timeString = this.padZero(hours, 2) + ':' + this.padZero(minutes, 2) + ':' + this.padZero(seconds, 2);

        // Update all possible timer display elements
        var timerElements = [
            'input[name="current_duration"]',
            '[name="current_duration"] input',
            '.o_field_widget[name="current_duration"] input',
            '#call_timer_display input',
            '#call_timer_display .o_field_widget input'
        ];

        var updated = false;
        timerElements.forEach(function (selector) {
            var elements = document.querySelectorAll(selector);
            elements.forEach(function (element) {
                if (element) {
                    element.value = timeString;
                    element.setAttribute('value', timeString);
                    updated = true;
                }
            });
        });

        if (updated) {
            console.log('Timer updated to:', timeString);
        }
    };

    CallTimerAutoUpdate.prototype.padZero = function (num, size) {
        var s = num + "";
        while (s.length < size) s = "0" + s;
        return s;
    };

    CallTimerAutoUpdate.prototype.stop = function () {
        this.isRunning = false;
        if (this.interval) {
            clearInterval(this.interval);
            this.interval = null;
        }
        console.log('Timer stopped');
    };

    // Initialize function
    function initializeCallTimer() {
        // Check if we're in a modal/dialog (wizard)
        var isInModal = document.querySelector('.modal-dialog') ||
            document.querySelector('.o_dialog') ||
            document.querySelector('.o_form_view');

        if (isInModal) {
            console.log('Modal detected, initializing call timer');
            var timer = new CallTimerAutoUpdate();
            timer.initialize();

            // Store reference for cleanup
            window.currentCallTimer = timer;

            // Cleanup on dialog close
            var observer = new MutationObserver(function (mutations) {
                mutations.forEach(function (mutation) {
                    mutation.removedNodes.forEach(function (node) {
                        if (node.nodeType === 1 && node.classList && (
                            node.classList.contains('modal-dialog') ||
                            node.classList.contains('o_dialog')
                        )) {
                            if (window.currentCallTimer) {
                                window.currentCallTimer.stop();
                                window.currentCallTimer = null;
                            }
                        }
                    });
                });
            });

            observer.observe(document.body, {
                childList: true,
                subtree: true
            });
        }
    }

    // Initialize when page loads
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initializeCallTimer);
    } else {
        initializeCallTimer();
    }

    // Also initialize on any new content load
    document.addEventListener('DOMContentLoaded', initializeCallTimer);
    window.addEventListener('load', initializeCallTimer);

    // Export for global access
    window.CallTimerAutoUpdate = CallTimerAutoUpdate;

})();