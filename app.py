import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score
from flask import Flask, request, jsonify, render_template, session, redirect
from flask_cors import CORS
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import config

# ------------------- OAuth Fix -------------------
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'
os.environ['OAUTHLIB_RELAX_TOKEN_SCOPE'] = '1'

# ------------------- Flask App -------------------
app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = config.SECRET_KEY
CORS(app, supports_credentials=True)

# ------------------- Load Models & Vectorizer -------------------
models = {
    'model1': pickle.load(open('models/knn_model.pkl', 'rb')),
    'model2': pickle.load(open('models/decision_tree_model.pkl', 'rb')),
    'model3': pickle.load(open('models/logistic_regression_model.pkl', 'rb')),
    'model4': pickle.load(open('models/naive_bayes_model.pkl', 'rb')),
    'model5': pickle.load(open('models/random_forest_model.pkl', 'rb')),
    'model6': pickle.load(open('models/svm_model.pkl', 'rb'))
}
vectorizer = pickle.load(open('models/vectorizer.pkl', 'rb'))

# ------------------- Compute Metrics -------------------
df = pd.read_csv('mail_data.csv', encoding='latin-1')
df = df[['Message', 'Category']].dropna()

X = df['Message']
y = df['Category']

_, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_test_vec = vectorizer.transform(X_test)

y_test_bin = (y_test.str.lower() == 'spam').astype(int)

metrics = {}
for name, model in models.items():
    y_pred = model.predict(X_test_vec)
    y_pred_bin = (pd.Series(y_pred).str.lower() == 'spam').astype(int)
    metrics[name] = {
        'accuracy': accuracy_score(y_test_bin, y_pred_bin),
        'precision': precision_score(y_test_bin, y_pred_bin, zero_division=0),
        'recall': recall_score(y_test_bin, y_pred_bin, zero_division=0)
    }

# ------------------- Pages -------------------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/gmail')
def gmail_page():
    return render_template('gmail.html')

@app.route('/manual')
def manual_page():
    return render_template('manual.html')

# ------------------- Manual Classification -------------------
@app.route('/classify', methods=['POST'])
def classify_email():
    data = request.get_json()
    email_vec = vectorizer.transform([data['email_content']])
    model = models[data['model_name']]
    prediction = model.predict(email_vec)[0]

    m = metrics[data['model_name']]
    return jsonify({
        'classification': 'Spam' if str(prediction).lower() == 'spam' else 'Not Spam',
        'accuracy': f"{m['accuracy']:.3f}",
        'precision': f"{m['precision']:.3f}",
        'recall': f"{m['recall']:.3f}"
    })

# ------------------- Gmail OAuth -------------------
@app.route('/gmail/authorize')
def gmail_authorize():
    flow = Flow.from_client_secrets_file(
        config.CREDENTIALS_FILE,
        scopes=config.SCOPES,
        redirect_uri=config.REDIRECT_URI
    )
    auth_url, _ = flow.authorization_url(
        access_type='offline',
        prompt='consent',
        include_granted_scopes='true'
    )
    return jsonify({'authorization_url': auth_url})

# ✅ FIXED CALLBACK (NO STATE DEPENDENCY)
@app.route('/oauth2callback')
def oauth2callback():
    try:
        flow = Flow.from_client_secrets_file(
            config.CREDENTIALS_FILE,
            scopes=config.SCOPES,
            redirect_uri=config.REDIRECT_URI
        )

        flow.fetch_token(authorization_response=request.url)
        credentials = flow.credentials

        service = build('gmail', 'v1', credentials=credentials)
        profile = service.users().getProfile(userId='me').execute()

        session['credentials'] = {
            'token': credentials.token,
            'refresh_token': credentials.refresh_token,
            'token_uri': credentials.token_uri,
            'client_id': credentials.client_id,
            'client_secret': credentials.client_secret,
            'scopes': credentials.scopes
        }
        session['user_email'] = profile.get('emailAddress', '')

        return redirect('/gmail?gmail_auth=success')

    except Exception as e:
        print("OAuth Error:", e)
        return redirect('/gmail?gmail_auth=error')

# ------------------- Fetch Gmail -------------------
@app.route('/gmail/fetch', methods=['POST'])
def fetch_gmail():
    if 'credentials' not in session:
        return jsonify({'error': 'Not authenticated'}), 401

    data = request.get_json()
    model_name = data.get('model_name', 'model3')
    max_results = min(data.get('max_results', 50), config.MAX_EMAILS_TO_FETCH)

    creds = Credentials(**session['credentials'])
    service = build('gmail', 'v1', credentials=creds)

    results = service.users().messages().list(userId='me', maxResults=max_results).execute()
    messages = results.get('messages', [])

    classified = []
    for msg in messages:
        m = service.users().messages().get(
            userId='me',
            id=msg['id'],
            format='metadata',
            metadataHeaders=['From', 'Subject', 'Date']
        ).execute()

        headers = {h['name']: h['value'] for h in m['payload']['headers']}
        subject = headers.get('Subject', '')

        pred = models[model_name].predict(vectorizer.transform([subject]))[0] if subject else 'ham'
        classified.append({
            'from': headers.get('From', ''),
            'subject': subject or '(No Subject)',
            'date': headers.get('Date', ''),
            'classification': 'Spam' if str(pred).lower() == 'spam' else 'Ham'
        })

    spam = sum(1 for e in classified if e['classification'] == 'Spam')
    return jsonify({
        'emails': classified,
        'total': len(classified),
        'spam_count': spam,
        'ham_count': len(classified) - spam,
        'model_used': model_name
    })

# ------------------- Status & Logout -------------------
@app.route('/gmail/status')
def gmail_status():
    return jsonify({
        'authenticated': 'credentials' in session,
        'email': session.get('user_email', '')
    })

@app.route('/gmail/logout', methods=['POST'])
def gmail_logout():
    session.clear()
    return jsonify({'message': 'Logged out'})

# ------------------- Run -------------------
if __name__ == '__main__':
    app.run(host=config.HOST, port=config.PORT, debug=True)
