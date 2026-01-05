# SmartMail Shield

**Real-Time Gmail Spam Protection** - An AI-powered email security application that automatically detects and classifies spam emails using multiple machine learning models.

## 🚀 Features

- **Real-time Spam Detection**: Instantly classify emails as spam or ham (legitimate) using advanced ML algorithms
- **Gmail Integration**: Connect your Gmail account and automatically scan your inbox for spam emails
- **Multiple ML Models**: Choose from 6 different classification algorithms:
  - K-Nearest Neighbors (KNN)
  - Decision Tree
  - Logistic Regression
  - Naive Bayes
  - Random Forest
  - Support Vector Machine (SVM)
- **Manual Classification**: Paste any email subject to get instant spam classification
- **Detailed Metrics**: View accuracy, precision, and recall metrics for each model
- **Secure OAuth**: Read-only access to Gmail with official Google OAuth2
- **Responsive UI**: Modern, professional interface that works on all devices

## 🛠️ Technology Stack

### Backend
- **Python 3.x**
- **Flask**: Web framework for the application
- **Pandas**: Data manipulation and analysis
- **Scikit-learn**: Machine learning algorithms for spam classification
- **Google APIs Client Library**: For Gmail integration and OAuth2 authentication

### Frontend
- **HTML5/CSS3/JavaScript**: Core web technologies
- **CSS3**: Responsive styling with modern UI design
- **JavaScript**: Dynamic functionality and API interactions

### Machine Learning
- **TfidfVectorizer**: Text vectorization for email content
- **Multiple Classification Algorithms**: KNN, Decision Tree, Logistic Regression, Naive Bayes, Random Forest, SVM

### Deployment
- **Gunicorn**: WSGI HTTP Server for Python applications
- **Render/Heroku**: Cloud deployment platforms

## 📋 Requirements

- Python 3.7 or higher
- Google Cloud Platform account (for Gmail integration)
- Gmail API credentials

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/sjnith/SMARTMAIL-SHEILD.git
cd SMARTMAIL-SHEILD
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up Gmail API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the Gmail API
4. Create OAuth 2.0 credentials
5. Download the credentials file as `credentials.json`
6. Add `http://localhost:5000/oauth2callback` as an authorized redirect URI

### 4. Train the Models
```bash
python train_models.py
```

### 5. Run the Application
```bash
python app.py
```

### 6. Access the Application
Open your browser and go to `http://localhost:5000`

## 📊 Machine Learning Models

The application uses 6 different machine learning models for spam classification:

1. **K-Nearest Neighbors (KNN)**: Uses distance-based classification
2. **Decision Tree**: Rule-based classification algorithm
3. **Logistic Regression**: Statistical approach for binary classification
4. **Naive Bayes**: Probabilistic classifier based on Bayes' theorem
5. **Random Forest**: Ensemble method using multiple decision trees
6. **Support Vector Machine (SVM)**: Uses hyperplanes to separate classes

All models are pre-trained and saved as pickle files in the `models/` directory.

## 🔐 Security & Privacy

- **Read-only Access**: The application only reads email metadata (subject, sender, date)
- **No Email Body Access**: The application does not read email content
- **No Data Storage**: Emails are not stored on the server
- **Temporary Sessions**: OAuth credentials are stored in temporary sessions
- **Secure Authentication**: Uses official Google OAuth2 for authentication

## 📁 Project Structure

```
SmartMail Shield/
│
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── train_models.py       # Model training script
├── requirements.txt      # Python dependencies
├── credentials.json      # Google API credentials (not included)
├── mail_data.csv         # Training dataset
│
├── models/               # Trained ML models
│   ├── knn_model.pkl
│   ├── decision_tree_model.pkl
│   ├── logistic_regression_model.pkl
│   ├── naive_bayes_model.pkl
│   ├── random_forest_model.pkl
│   ├── svm_model.pkl
│   └── vectorizer.pkl
│
├── templates/            # HTML templates
│   ├── index.html        # Landing page
│   ├── gmail.html        # Gmail integration page
│   └── manual.html       # Manual classification page
│
├── static/               # Static assets
│   ├── style.css         # Styling
│   └── scripts.js        # JavaScript
│
├── GMAIL_SETUP_GUIDE.txt # Gmail integration guide
├── DEPLOYMENT_GUIDE.txt  # Deployment instructions
└── README.md            # This file
```

## 🌐 Deployment

### Deploy to Render (Recommended)
1. Create a GitHub repository with your code
2. Sign up at [Render](https://render.com/)
3. Create a new Web Service and connect your GitHub repository
4. Set the build command: `pip install -r requirements.txt`
5. Set the start command: `gunicorn app:app`
6. Add environment variables:
   - `SECRET_KEY`: Your secret key
   - `REDIRECT_URI`: Your app's OAuth callback URL
7. Upload `credentials.json` as a secret file

### Environment Variables Required
- `SECRET_KEY`: Flask session secret key
- `REDIRECT_URI`: OAuth redirect URI for production

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🐛 Troubleshooting

- **Credentials file not found**: Ensure `credentials.json` is in the project root
- **OAuth redirect URI mismatch**: Verify the redirect URI matches in Google Cloud Console
- **Models not loading**: Check that the `models/` directory exists with all model files

## 📞 Support

For support, please open an issue in the GitHub repository.

---

Made with ❤️ for safer email experiences.