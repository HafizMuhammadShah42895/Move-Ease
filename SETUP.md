# Move-Ease Setup Guide

## Quick Start

Follow these steps to get Move-Ease running on your local machine.

### 1. Prerequisites Check

Before starting, ensure you have:
- Python 3.8+ installed (`python --version`)
- MySQL Server installed and running
- pip package manager (`pip --version`)
- Git installed (`git --version`)

### 2. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/Move-Ease.git
cd Move-Ease

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup

```bash
# Login to MySQL
mysql -u root -p

# Create database
CREATE DATABASE moveease_db;

# Exit MySQL
exit;
```

### 4. Environment Configuration

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your actual credentials
# Use a text editor to update:
# - SECRET_KEY (generate a random string)
# - MYSQL_PASSWORD (your MySQL password)
# - MYSQL_DB (use 'moveease_db' or your chosen name)
# - Email credentials (Gmail App Password)
# - Stripe API keys (from Stripe Dashboard)
# - AI API keys (Groq and Cartesia)
```

### 5. Initialize Database Tables

The application will create tables automatically on first run, or you can use Flask-Migrate:

```bash
# If using Flask-Migrate (optional)
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 6. Run the Application

```bash
python run.py
```

The application will start on `http://localhost:5000`

**Note:** First startup may take 30-60 seconds as AI models are loaded.

### 7. Create Admin Account

You'll need to manually create an admin account in the database:

```sql
-- Login to MySQL
mysql -u root -p

-- Use your database
USE moveease_db;

-- Insert admin (password should be hashed in production)
INSERT INTO Admin (Name, Email, Password) 
VALUES ('Admin', 'admin@moveease.com', 'hashed_password_here');
```

## API Keys Setup

### Gmail App Password
1. Go to Google Account settings
2. Enable 2-Factor Authentication
3. Generate App Password for "Mail"
4. Use this password in MAIL_PASSWORD

### Stripe Keys
1. Sign up at https://stripe.com
2. Go to Developers > API Keys
3. Copy Test keys for development

### Groq API Key
1. Sign up at https://groq.com
2. Navigate to API Keys section
3. Generate new API key

### Cartesia API Key
1. Sign up at https://cartesia.ai
2. Access your dashboard
3. Generate API key

## Troubleshooting

### Database Connection Error
- Verify MySQL is running
- Check credentials in .env file
- Ensure database exists

### Email Not Sending
- Verify Gmail App Password is correct
- Check if 2FA is enabled on Gmail
- Ensure MAIL_USE_TLS=True

### AI Agent Not Responding
- Check GROQ_API_KEY is valid
- Ensure internet connection is stable
- Wait for models to load (first request may be slow)

### Port Already in Use
```bash
# Change port in run.py
app.run(debug=False, port=5001)  # Use different port
```

## Development Tips

- Use `debug=True` in run.py for development
- Check logs for detailed error messages
- Test payment with Stripe test cards
- Use MySQL Workbench for database management

## Need Help?

- Check the main README.md for detailed documentation
- Review error logs in the console
- Ensure all dependencies are installed correctly

---

Happy coding! 🚀
