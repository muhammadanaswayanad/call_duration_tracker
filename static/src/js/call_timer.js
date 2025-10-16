/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component, useState, onMounted, onWillUnmount } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

/**
 * Call Timer Component
 * Provides real-time timer updates for ongoing calls
 */
class CallTimer extends Component {
    setup() {
        this.orm = useService("orm");
        this.state = useState({
            duration: "00:00:00",
            isRunning: false,
            startTime: null
        });

        this.intervalId = null;

        onMounted(() => {
            if (this.props.callLogId && this.props.state === 'ongoing') {
                this.initializeTimer();
            }
        });

        onWillUnmount(() => {
            this.stopTimer();
        });
    }

    async initializeTimer() {
        try {
            const result = await this.orm.call(
                'call.log',
                'read',
                [this.props.callLogId],
                { fields: ['start_time', 'state'] }
            );

            if (result.length > 0) {
                const callLog = result[0];
                if (callLog.state === 'ongoing') {
                    this.state.startTime = new Date(callLog.start_time);
                    this.startTimer();
                }
            }
        } catch (error) {
            console.error('Error initializing call timer:', error);
        }
    }

    startTimer() {
        if (this.intervalId) {
            clearInterval(this.intervalId);
        }

        this.state.isRunning = true;
        this.intervalId = setInterval(() => {
            this.updateDuration();
        }, 1000);
        this.updateDuration(); // Update immediately
    }

    updateDuration() {
        if (!this.state.startTime) return;

        const now = new Date();
        const diff = Math.floor((now - this.state.startTime) / 1000);

        const hours = Math.floor(diff / 3600);
        const minutes = Math.floor((diff % 3600) / 60);
        const seconds = diff % 60;

        this.state.duration = `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
    }

    stopTimer() {
        if (this.intervalId) {
            clearInterval(this.intervalId);
            this.intervalId = null;
        }
        this.state.isRunning = false;
    }

    static template = "call_duration_tracker.CallTimer";
    static props = {
        callLogId: { type: Number, optional: true },
        state: { type: String, optional: true }
    };
}

// Register the component
registry.category("components").add("CallTimer", CallTimer);

// Auto-timer functionality for wizard views
function initializeWizardTimer() {
    let timerInterval;
    let startTime;

    function startAutoTimer() {
        // Get start time from hidden field or data attribute
        const startTimeElement = document.querySelector('[data-field="start_time"] input') ||
            document.querySelector('input[name="start_time"]');

        if (startTimeElement && startTimeElement.value) {
            startTime = new Date(startTimeElement.value);

            // Clear any existing interval
            if (timerInterval) {
                clearInterval(timerInterval);
            }

            // Start the timer
            timerInterval = setInterval(updateTimerDisplay, 1000);
            updateTimerDisplay(); // Update immediately
        }
    }

    function updateTimerDisplay() {
        if (!startTime) return;

        const now = new Date();
        const diff = Math.floor((now - startTime) / 1000);

        const hours = Math.floor(diff / 3600);
        const minutes = Math.floor((diff % 3600) / 60);
        const seconds = diff % 60;

        const timeString = `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;

        // Update all timer displays
        const timerDisplays = document.querySelectorAll('#call_timer_display input, [data-field="current_duration"] input');
        timerDisplays.forEach(display => {
            if (display) {
                display.value = timeString;
                display.setAttribute('value', timeString);
            }
        });
    }

    function stopAutoTimer() {
        if (timerInterval) {
            clearInterval(timerInterval);
            timerInterval = null;
        }
    }

    // Initialize when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', function () {
            setTimeout(startAutoTimer, 500);
        });
    } else {
        setTimeout(startAutoTimer, 500);
    }

    // Stop timer when leaving the page
    window.addEventListener('beforeunload', stopAutoTimer);

    // Return control functions for external use
    return {
        start: startAutoTimer,
        stop: stopAutoTimer,
        update: updateTimerDisplay
    };
}

// Initialize timer when script loads
window.CallTimerController = initializeWizardTimer();

export default CallTimer;