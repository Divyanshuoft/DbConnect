// Database Console JavaScript Functionality
// Handles HTMX interactions, loading states, and UI enhancements

/**
 * Add loading states for HTMX requests
 */
document.addEventListener('htmx:beforeRequest', function(evt) {
  const target = document.querySelector(evt.detail.target);
  if (target) {
    target.classList.add('loading');
    target.textContent = '';
  }
});

document.addEventListener('htmx:afterRequest', function(evt) {
  const target = document.querySelector(evt.detail.target);
  if (target) {
    target.classList.remove('loading');
  }
});

/**
 * Enhanced form interactions with subtle animations
 */
function initializeFormAnimations() {
  document.querySelectorAll('.form-input').forEach(input => {
    // Add focus animations
    input.addEventListener('focus', function() {
      const card = this.closest('.db-card');
      if (card) {
        card.style.transform = 'translateY(-4px)';
      }
    });
    
    // Reset animations on blur
    input.addEventListener('blur', function() {
      const card = this.closest('.db-card');
      if (card) {
        card.style.transform = 'translateY(-8px)';
      }
    });
  });
}

/**
 * Form validation helpers
 */
function validateEmail(email) {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

function validateNumericRange(value, min = 0, max = 1) {
  const num = parseFloat(value);
  return !isNaN(num) && num >= min && num <= max;
}

/**
 * Enhanced form submission with validation
 */
function setupFormValidation() {
  document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function(e) {
      const emailInputs = form.querySelectorAll('input[type="email"]');
      const numberInputs = form.querySelectorAll('input[type="number"]');
      
      // Validate email fields
      emailInputs.forEach(input => {
        if (input.value && !validateEmail(input.value)) {
          e.preventDefault();
          showValidationError(input, 'Please enter a valid email address');
          return;
        }
      });
      
      // Validate number fields
      numberInputs.forEach(input => {
        const min = parseFloat(input.getAttribute('min')) || 0;
        const max = parseFloat(input.getAttribute('max')) || 1;
        
        if (input.value && !validateNumericRange(input.value, min, max)) {
          e.preventDefault();
          showValidationError(input, `Please enter a value between ${min} and ${max}`);
          return;
        }
      });
    });
  });
}

/**
 * Show validation error message
 */
function showValidationError(input, message) {
  // Remove existing error
  const existingError = input.parentNode.querySelector('.error-message');
  if (existingError) {
    existingError.remove();
  }
  
  // Add error styling
  input.style.borderColor = '#d63031';
  input.style.boxShadow = '0 0 0 3px rgba(214, 48, 49, 0.1)';
  
  // Create error message
  const errorDiv = document.createElement('div');
  errorDiv.className = 'error-message';
  errorDiv.style.cssText = `
    color: #d63031;
    font-size: 0.8rem;
    margin-top: 0.25rem;
    font-weight: 500;
  `;
  errorDiv.textContent = message;
  
  input.parentNode.appendChild(errorDiv);
  
  // Remove error on input
  input.addEventListener('input', function() {
    this.style.borderColor = '';
    this.style.boxShadow = '';
    const errorMsg = this.parentNode.querySelector('.error-message');
    if (errorMsg) {
      errorMsg.remove();
    }
  }, { once: true });
}

/**
 * Status indicator management
 */
function updateStatusIndicators() {
  document.querySelectorAll('.status-indicator').forEach(indicator => {
    // Simulate connection status (in real app, this would check actual DB connections)
    const isConnected = Math.random() > 0.1; // 90% chance of being "connected"
    
    if (isConnected) {
      indicator.style.background = '#00b894';
      indicator.title = 'Database Connected';
    } else {
      indicator.style.background = '#d63031';
      indicator.style.animation = 'none';
      indicator.title = 'Database Disconnected';
    }
  });
}

/**
 * Keyboard shortcuts
 */
function setupKeyboardShortcuts() {
  document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + Enter to submit focused form
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      const activeElement = document.activeElement;
      if (activeElement && activeElement.form) {
        const submitBtn = activeElement.form.querySelector('button[type="submit"]');
        if (submitBtn) {
          submitBtn.click();
        }
      }
    }
    
    // Escape to clear focused input
    if (e.key === 'Escape') {
      const activeElement = document.activeElement;
      if (activeElement && activeElement.tagName === 'INPUT') {
        activeElement.blur();
      }
    }
  });
}

/**
 * Auto-refresh functionality for real-time updates
 */
function setupAutoRefresh() {
  // This could be configured per database type
  const refreshIntervals = {
    redis: 5000,    // 5 seconds for cache
    influx: 10000,  // 10 seconds for metrics
    // Add more as needed
  };
  
  Object.entries(refreshIntervals).forEach(([dbType, interval]) => {
    const card = document.querySelector(`.db-card.${dbType}`);
    if (card) {
      const showButton = card.querySelector('.btn-secondary');
      if (showButton && showButton.hasAttribute('hx-get')) {
        setInterval(() => {
          // Only auto-refresh if the car
            // is currently visible (not collapsed)
            if (!card.classList.contains('collapsed')) {
                showButton.click();
            }
        }, interval);
      }
    }
  });
}