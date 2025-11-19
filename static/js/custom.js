/**
 * Physics Through Story - Custom JavaScript
 */

// Smooth scroll to top
function scrollToTop() {
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Add scroll-to-top button
document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // Track audio plays for analytics
    const audioPlayers = document.querySelectorAll('audio');
    audioPlayers.forEach(audio => {
        audio.addEventListener('play', function() {
            console.log('Episode played:', this.dataset.episode);
            // Add Google Analytics tracking here if needed
        });
        
        audio.addEventListener('ended', function() {
            console.log('Episode completed:', this.dataset.episode);
            // Add completion tracking here
        });
    });
    
    // Confirm before leaving page with unsaved form
    const forms = document.querySelectorAll('form');
    let formModified = false;
    
    forms.forEach(form => {
        form.addEventListener('change', () => {
            formModified = true;
        });
        
        form.addEventListener('submit', () => {
            formModified = false;
        });
    });
    
    window.addEventListener('beforeunload', function(e) {
        if (formModified) {
            e.preventDefault();
            e.returnValue = '';
        }
    });
});

// Loading spinner for form submissions
document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function(e) {
        const submitBtn = form.querySelector('input[type="submit"], button[type="submit"]');
        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Submitting...';
        }
    });
});

// Bootstrap tooltips initialization
const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl));
