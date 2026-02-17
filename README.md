# Move-Ease 🚚

A comprehensive moving and logistics management system with AI-powered assistance for seamless relocation services.

## 📌 Description

Move-Ease is a full-stack web application that connects customers with truck owners and manages the entire moving process. The platform features an intelligent AI agent powered by LangGraph and RAG (Retrieval-Augmented Generation) to assist users with booking inquiries, policy questions, and service information. It streamlines booking management, payment processing, real-time tracking, and staff coordination.

## 📌 Features

- **Customer Portal**
  - Book moving services with multiple truck types (Mazda, Shehzore, Truck)
  - Real-time truck availability checking
  - Secure online payment via Stripe
  - Booking tracking and management
  - Service reviews and ratings
  - Email notifications for booking updates

- **Truck Owner Portal**
  - Register and manage trucks
  - View booking assignments
  - Track earnings and payment history

- **Admin Dashboard**
  - Approve/reject bookings and truck registrations
  - Assign trucks and staff to bookings
  - Manage pricing and truck availability
  - View analytics and reports
  - Handle cancellations and refunds

- **Staff Management**
  - Staff assignment to bookings
  - Status tracking (Active, Inactive, On Leave)
  - Performance reviews

- **AI-Powered Assistant**
  - Natural language query handling using LangGraph
  - RAG-based knowledge retrieval from company policies
  - Voice interaction support via Cartesia
  - Multi-language support with Groq LLM

- **Real-time Features**
  - Live booking tracking
  - Automated email notifications
  - Dynamic pricing calculation based on distance

## 📌 Tech Stack

**Backend:**
- Python 3.x
- Flask (Web Framework)
- SQLAlchemy (ORM)
- MySQL (Database)
- Flask-Mail (Email Service)

**Frontend:**
- HTML5, CSS3, JavaScript
- Bootstrap (UI Framework)
- Jinja2 (Templating)

**AI & Machine Learning:**
- LangGraph (Agent Orchestration)
- LangChain (LLM Framework)
- Groq (LLM Provider)
- ChromaDB (Vector Database)
- Sentence Transformers (Embeddings)
- Cartesia (Voice Synthesis)

**Payment & APIs:**
- Stripe (Payment Processing)
- Geopy (Location Services)

**Other Tools:**
- python-dotenv (Environment Management)
- WTForms (Form Validation)

## 📌 Installation Steps

### Prerequisites
- Python 3.8 or higher
- MySQL Server
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/Move-Ease.git
   cd Move-Ease
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - Copy `.env.example` to `.env`
   - Update the following variables:
     ```
     SECRET_KEY=your_secret_key_here
     MYSQL_HOST=localhost
     MYSQL_USER=your_mysql_user
     MYSQL_PASSWORD=your_mysql_password
     MYSQL_DB=your_database_name
     
     MAIL_SERVER=smtp.gmail.com
     MAIL_PORT=587
     MAIL_USE_TLS=True
     MAIL_USERNAME=your_email@gmail.com
     MAIL_PASSWORD=your_app_password
     MAIL_DEFAULT_SENDER=your_email@gmail.com
     
     STRIPE_SECRET_KEY=your_stripe_secret_key
     STRIPE_PUBLISHABLE_KEY=your_stripe_publishable_key
     
     GROQ_API_KEY=your_groq_api_key
     CARTESIA_API_KEY=your_cartesia_api_key
     ```

5. **Set up the database**
   ```bash
   # Create MySQL database
   mysql -u root -p
   CREATE DATABASE your_database_name;
   exit;
   ```

6. **Initialize the database tables**
   - Run the SQL schema or use Flask-Migrate to create tables
   - Ensure all models from `app/models.py` are created

7. **Run the application**
   ```bash
   python run.py
   ```

8. **Access the application**
   - Open your browser and navigate to `http://localhost:5000`

## 📌 Usage

### For Customers
1. Register an account with email, phone, and CNIC
2. Browse available truck types and check availability
3. Create a booking by providing pickup/dropoff addresses and move date
4. Complete payment via Stripe
5. Track your booking status and assigned trucks
6. Use the AI chatbot for instant assistance

### For Truck Owners
1. Register as a truck owner
2. Add your trucks with details (type, number plate)
3. Wait for admin approval
4. View assigned bookings and manage availability

### For Admins
1. Login to admin dashboard
2. Review and approve pending bookings and truck registrations
3. Assign available trucks and staff to confirmed bookings
4. Manage pricing, cancellations, and refunds
5. Monitor system analytics

### AI Assistant
- Click the chat icon to interact with the AI agent
- Ask questions about services, pricing, policies, or booking status
- Use voice input for hands-free interaction

## 📌 Project Structure

```
Move-Ease/
├── app/
│   ├── admin/          # Admin routes and logic
│   ├── agents/         # AI agent (LangGraph)
│   ├── auth/           # Authentication routes
│   ├── customer/       # Customer routes
│   ├── rag/            # RAG system for AI
│   ├── static/         # CSS, JS, images
│   ├── templates/      # HTML templates
│   ├── voice/          # Voice interaction
│   ├── __init__.py     # App factory
│   ├── models.py       # Database models
│   └── utils.py        # Helper functions
├── .env.example        # Environment template
├── .gitignore          # Git ignore rules
├── config.py           # Configuration
├── requirements.txt    # Dependencies
├── run.py              # Application entry point
└── README.md           # Documentation
```

## 📌 API Keys Required

- **Stripe**: For payment processing - [Get API Keys](https://stripe.com)
- **Groq**: For LLM inference - [Get API Key](https://groq.com)
- **Cartesia**: For voice synthesis - [Get API Key](https://cartesia.ai)
- **Gmail App Password**: For email notifications - [Setup Guide](https://support.google.com/accounts/answer/185833)

## 📌 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add YourFeature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

## 📌 License

This project is licensed under the MIT License.

## 📌 Contact

For questions or support, please contact the development team.

---

**Note**: This is a university final year project (FYP) demonstrating modern web development practices with AI integration.
