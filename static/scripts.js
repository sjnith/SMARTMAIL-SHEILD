// Check Gmail authentication status on page load
window.onload = function() {
    checkGmailStatus();
    
    // Check if redirected from OAuth
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('gmail_auth') === 'success') {
        alert('✅ Successfully connected to Gmail!');
        checkGmailStatus();
        // Clean URL
        window.history.replaceState({}, document.title, window.location.pathname);
    } else if (urlParams.get('gmail_auth') === 'error') {
        alert('❌ Gmail authentication failed: ' + urlParams.get('message'));
    }
};

// Check if user is authenticated with Gmail
function checkGmailStatus() {
    fetch('/gmail/status')
        .then(response => response.json())
        .then(data => {
            const authStatus = document.getElementById('authStatus');
            const loginBtn = document.getElementById('gmailLoginBtn');
            const logoutBtn = document.getElementById('gmailLogoutBtn');
            const gmailActions = document.getElementById('gmailActions');
            const connectedEmail = document.getElementById('connectedEmail');
            const userEmail = document.getElementById('userEmail');
            
            if (authStatus && loginBtn && logoutBtn && gmailActions) {  // Only run if elements exist (Gmail page)
                if (data.authenticated) {
                    authStatus.textContent = '✅ Connected to Gmail';
                    authStatus.style.color = 'green';
                    loginBtn.style.display = 'none';
                    logoutBtn.style.display = 'inline-block';
                    gmailActions.style.display = 'block';
                    
                    // Show connected email if available
                    if (data.email && connectedEmail && userEmail) {
                        userEmail.textContent = data.email;
                        connectedEmail.style.display = 'block';
                    }
                } else {
                    authStatus.textContent = '❌ Not connected to Gmail';
                    authStatus.style.color = 'red';
                    loginBtn.style.display = 'inline-block';
                    logoutBtn.style.display = 'none';
                    gmailActions.style.display = 'none';
                    
                    // Hide email display
                    if (connectedEmail) {
                        connectedEmail.style.display = 'none';
                    }
                }
            }
        })
        .catch(err => {
            console.error(err);
            const authStatus = document.getElementById('authStatus');
            if (authStatus) {
                authStatus.textContent = '⚠️ Error checking Gmail status';
            }
        });
}

// Login to Gmail
function loginGmail() {
    fetch('/gmail/authorize')
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert('Error: ' + data.message || data.error);
            } else {
                // Redirect to Google OAuth
                window.location.href = data.authorization_url;
            }
        })
        .catch(err => {
            console.error(err);
            alert('Failed to initiate Gmail login');
        });
}

// Logout from Gmail
function logoutGmail() {
    if (!confirm('Are you sure you want to disconnect from Gmail?')) {
        return;
    }
    
    fetch('/gmail/logout', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            alert('✅ Disconnected from Gmail');
            checkGmailStatus();
            const gmailResults = document.getElementById('gmailResults');
            if (gmailResults) {
                gmailResults.style.display = 'none';
            }
        })
        .catch(err => {
            console.error(err);
            alert('Error logging out');
        });
}

// Fetch and classify Gmail emails
function fetchGmailEmails() {
    const modelName = document.getElementById('modelSelect').value;
    const emailCount = parseInt(document.getElementById('emailCount').value);
    const fetchBtn = document.getElementById('fetchEmailsBtn');
    
    fetchBtn.disabled = true;
    fetchBtn.textContent = '⏳ Fetching emails...';
    
    const gmailResults = document.getElementById('gmailResults');
    if (gmailResults) {
        gmailResults.style.display = 'none';
    }
    
    fetch('/gmail/fetch', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            model_name: modelName,
            max_results: emailCount
        })
    })
    .then(response => response.json())
    .then(data => {
        fetchBtn.disabled = false;
        fetchBtn.textContent = '📥 Fetch & Classify My Emails';
        
        if (data.error) {
            alert('Error: ' + data.error);
            return;
        }
        
        displayGmailResults(data);
    })
    .catch(err => {
        console.error(err);
        fetchBtn.disabled = false;
        fetchBtn.textContent = '📥 Fetch & Classify My Emails';
        alert('Network error while fetching emails');
    });
}

// Display Gmail classification results
function displayGmailResults(data) {
    const resultsDiv = document.getElementById('gmailResults');
    const statsDiv = document.getElementById('emailStats');
    const listDiv = document.getElementById('emailList');
    
    if (!resultsDiv || !statsDiv || !listDiv) return;  // Only run if on Gmail page
    
    // Display statistics
    const spamPercentage = ((data.spam_count / data.total) * 100).toFixed(1);
    statsDiv.innerHTML = `
        <h3>Summary</h3>
        <p><strong>Total Emails:</strong> ${data.total}</p>
        <p><strong>Spam:</strong> ${data.spam_count} (${spamPercentage}%)</p>
        <p><strong>Ham (Not Spam):</strong> ${data.ham_count} (${(100 - spamPercentage).toFixed(1)}%)</p>
        <p><strong>Model Used:</strong> ${getModelName(data.model_used)}</p>
    `;
    
    // Display email list
    let emailHTML = '<table class="email-table"><thead><tr><th>From</th><th>Subject</th><th>Date</th><th>Classification</th></tr></thead><tbody>';
    
    data.emails.forEach(email => {
        const classLabel = email.classification === 'Spam' 
            ? '<span class="spam-label">🚫 SPAM</span>' 
            : '<span class="ham-label">✅ HAM</span>';
        
        emailHTML += `
            <tr class="${email.classification.toLowerCase()}-row">
                <td>${escapeHtml(email.from)}</td>
                <td>${escapeHtml(email.subject)}</td>
                <td>${escapeHtml(email.date)}</td>
                <td>${classLabel}</td>
            </tr>
        `;
    });
    
    emailHTML += '</tbody></table>';
    listDiv.innerHTML = emailHTML;
    
    resultsDiv.style.display = 'block';
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

// Get model friendly name
function getModelName(modelId) {
    const modelNames = {
        'model1': 'K Nearest Neighbour',
        'model2': 'Decision Tree',
        'model3': 'Logistic Regression',
        'model4': 'Naive Bayes',
        'model5': 'Random Forest',
        'model6': 'Support Vector Machine'
    };
    return modelNames[modelId] || modelId;
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Original classify email function
function classifyEmail() {
    const emailInput = document.getElementById('emailInput');
    const modelSelect = document.getElementById('modelSelect');
    const classificationOutput = document.getElementById('classificationOutput');
    const accuracy = document.getElementById('accuracy');
    const precision = document.getElementById('precision');
    const recall = document.getElementById('recall');
    
    if (!emailInput || !modelSelect || !classificationOutput || !accuracy || !precision || !recall) return;  // Only run if on Manual page
    
    const emailContent = emailInput.value.trim();
    const modelName = modelSelect.value;

    // Show loading state
    classificationOutput.textContent = 'Classifying...';
    accuracy.textContent = 'Accuracy: -';
    precision.textContent = 'Precision: -';
    recall.textContent = 'Recall: -';

    if (!emailContent) {
        classificationOutput.textContent = 'Please enter some text!';
        return;
    }

    fetch('/classify', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            email_content: emailContent,
            model_name: modelName
        })
    })
    .then(response => response.json())
    .then(data => {
        // This now works because backend sends correct JSON
        classificationOutput.textContent = 
            data.classification || 'Error';

        accuracy.textContent = 
            'Accuracy: ' + (data.accuracy || '-');
        precision.textContent = 
            'Precision: ' + (data.precision || '-');
        recall.textContent = 
            'Recall: ' + (data.recall || '-');
    })
    .catch(err => {
        console.error(err);
        classificationOutput.textContent = 'Network Error';
    });
}