                             LSA Service Booking & Payment Management System 

A production-oriented backend application for managing Learning Support Assistant (LSA) services, parent booking requests, LSA availability, and payment processing.
This project is developed using Python, Django, Django REST Framework, and MySQL. It focuses on RESTful API development, secure authentication, database integrity, booking validation, query optimization, payment webhook handling, automated testing, and maintainable backend architecture.

                                      📌 Project Overview 

The LSA Service Booking & Payment Management System is a backend platform designed to support a digital service that connects parents with Learning Support Assistants (LSAs). The system manages the complete service booking workflow, including:

- User authentication
- Parent management
- LSA profile management
- LSA search and availability
- Service booking
- Booking validation
- Prevention of overlapping bookings
- Payment management
- Payment webhook processing
- Booking status updates
- Database management
- Automated testing
The application provides RESTful APIs that allow frontend applications or API clients to communicate with the backend efficiently.

                                         🎯 Project Objective 

The main objective of this project is to build a reliable and production-oriented backend for an LSA service booking platform.
The project focuses on:

- Clean and modular backend architecture
- RESTful API design
- Relational database modeling
- Data validation
- Prevention of double bookings
- Efficient database queries
- N+1 query optimization
- Payment event handling
- Automated testing
- Secure authentication
- Error handling
- Maintainable and scalable code

                                            ✨ Key Features

🔐 Authentication

- JWT-based authentication
- Secure login and token management
- Protected API endpoints
- Access and refresh token support

👤 Parent Management

- Parent/user registration and management
- Parent information associated with bookings
- Secure access to booking-related operations

👩‍🏫 LSA Management

- LSA profile management
- LSA skills and service information
- LSA availability search
- Skill-based filtering

📅 Booking Management

- Create service booking requests
- Validate booking details
- Check LSA availability
- Prevent overlapping sessions
- Maintain booking status
- Track booking creation time

🚫 Double-Booking Prevention

The system validates the requested booking time against existing bookings for the selected LSA.

If an existing booking overlaps with the requested time slot, the new booking request is rejected.

Example:

    Existing Booking
    10:00 AM ---------------- 11:00 AM

    New Booking
    10:30 AM ---------------- 11:30 AM

    Result: Booking rejected because the sessions overlap.

💳 Payment Management

- Payment status tracking
- Transaction information management
- Payment success/failure handling
- Booking status updates based on payment events

🔔 Payment Webhook

The system provides a webhook endpoint for receiving payment success/failure events from an external or mock payment service.

The webhook processes the event and updates the corresponding payment and booking status.

⚡ Query Optimization

The application uses Django ORM optimization techniques such as:

- `select_related()`
- `prefetch_related()`
- Database-level filtering
- Appropriate relational modeling
- Efficient query construction

These techniques help reduce unnecessary database queries and avoid N+1 query problems.

🧪 Automated Testing

The project includes automated tests covering:

- Successful requests
- Invalid requests
- Booking conflicts
- Authentication
- LSA search
- Payment processing
- Edge cases
- Failure scenarios


# 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Django | Web framework |
| Django REST Framework | REST API development |
| MySQL | Relational database |
| Django ORM | Database interaction |
| JWT | Authentication |
| Requests | External API integration |
| Pytest / unittest | Automated testing |
| Git | Version control |
| GitHub | Source code management |
| Postman | API testing |
| Visual Studio Code | Development environment |


                                            🏗️ System Architecture

The application follows Django's MVT architecture and uses Django REST Framework for RESTful API development.

    Client / Frontend
           |
           v
       REST API
           |
           v
    Django REST Framework
           |
      +----+----+
      |         |
      v         v
    Views    Serializers
      |         |
      +----+----+
           |
           v
      Django ORM
           |
           v
      MySQL Database

The major backend components are:

- Models
- Serializers
- API Views
- URL Routing
- Authentication
- Database Layer
- Validation
- Testing

                                       🧩 Django MVT Architecture

Django follows the Model-View-Template architecture.

Model: Models define the database structure and relationships.
View: Views handle API requests, business logic, validation, and responses.
Template: Templates are responsible for presentation when required. For REST APIs, JSON responses are primarily used instead of traditional HTML rendering.
Django REST Framework extends the architecture with serializers, API views, authentication, permissions, and request/response handling.

                                          🗄️ Database Design

The application uses a relational MySQL database.
The major entities are:

- Parent
- LSA Profile
- Booking
- Payment

Logical relationship:

    Parent
       |
       | creates
       v
    Booking
       |
       | assigned to
       v
    LSA Profile

    Booking
       |
       | has
       v
    Payment

The database is designed to maintain clear relationships between users, LSAs, bookings, and payments.

📊 Main Entities
Parent: Represents the parent/user who creates a booking request.

Typical attributes include:

- ID
- Name
- Email
- Phone
- Created timestamp

LSA Profile: Represents a Learning Support Assistant.

Typical attributes include:

- ID
- Name
- Skills
- Experience
- Availability
- Created timestamp

Booking: Represents a service booking request.

Typical attributes include:

- ID
- Parent
- LSA
- Booking date
- Start time
- End time
- Booking status
- Created timestamp

Payment: Represents payment information associated with a booking.

Typical attributes include:

- ID
- Booking
- Transaction ID
- Amount
- Payment status
- Created timestamp

🔗 Entity Relationships

The major relationships are:

    Parent 1 ---- * Booking

    LSA 1 ---- * Booking

    Booking 1 ---- * Payment

These relationships allow the application to maintain structured and normalized data.


# 🔌 REST API

The application exposes RESTful APIs using Django REST Framework.

## Authentication APIs

### Obtain JWT Token

    POST /api/token/

Used to authenticate a user and obtain access and refresh tokens.

### Refresh JWT Token

    POST /api/token/refresh/

Used to obtain a new access token using a valid refresh token.


# 📅 Booking API

## Create Booking

    POST /api/bookings/

Creates a new service booking request.

Example request:

    {
        "lsa": 1,
        "booking_date": "2026-08-15",
        "start_time": "10:00",
        "end_time": "11:00"
    }

The request is validated before the booking is stored in the database.

Validation includes:

- Required fields
- Valid date
- Valid start and end times
- LSA availability
- Existing booking conflicts
- Valid relationships


# 🔎 LSA Search API

    GET /api/v1/lsas/search/

Retrieves available LSAs based on search criteria such as skills.

Example:

    GET /api/v1/lsas/search/?skill=Mathematics

The query is designed to efficiently retrieve matching LSAs while minimizing unnecessary database queries.


# 💳 Payment Webhook

    POST /api/payments/webhook/

The payment webhook receives payment success or failure events from an external payment service.

Example request:

    {
        "transaction_id": "TXN12345",
        "booking_id": 10,
        "status": "success"
    }

The backend validates the event and updates the payment and corresponding booking status.


# 🔄 Booking Workflow

The complete booking workflow is:

    User Login
        |
        v
    Search for LSA
        |
        v
    Select LSA
        |
        v
    Submit Booking Request
        |
        v
    Validate Request
        |
        v
    Check LSA Availability
        |
        v
    Check Overlapping Bookings
        |
        +----------------+
        |                |
       Yes               No
        |                |
        v                v
    Reject Booking   Create Booking
                         |
                         v
                  Payment Processing
                         |
                         v
                  Payment Webhook
                         |
                  +------+------+
                  |             |
               Success        Failure
                  |             |
                  v             v
          Confirm Booking   Update Status


                                            ⚡ N+1 Query Problem

The N+1 query problem occurs when an application performs one query to retrieve a collection of objects and then performs additional queries for each related object.

For example:

    1 query -> retrieve LSAs

    N queries -> retrieve related information for each LSA

    Total = 1 + N queries

This can significantly affect API performance when the number of records increases.


# 🚀 Query Optimization

Django ORM provides techniques to reduce unnecessary database queries.

## select_related()

`select_related()` is useful for foreign-key and one-to-one relationships.

Example:

    queryset = Booking.objects.select_related(
        "parent",
        "lsa"
    )

This can retrieve related objects using SQL joins instead of additional database queries.

## prefetch_related()

`prefetch_related()` is useful for many-to-many and reverse relationships.

Example:

    queryset = LSA.objects.prefetch_related(
        "skills"
    )

Using these techniques helps reduce the number of database queries and improves API performance.


                                            🔐 Security

The application follows secure backend development practices.

Security features include:

- JWT authentication
- Protected API endpoints
- Request validation
- Serializer validation
- Authentication and permissions
- Secure database configuration
- Environment variables
- Exception handling
- Avoiding exposure of sensitive credentials

Sensitive values such as passwords, secret keys, and API credentials should never be committed to GitHub.


                                       🌱 Environment Variables

Sensitive configuration should be stored in environment variables.

Example `.env` configuration:

    SECRET_KEY=your_secret_key

    DEBUG=True

    DB_NAME=your_database_name
    DB_USER=your_database_user
    DB_PASSWORD=your_database_password
    DB_HOST=localhost
    DB_PORT=3306

The `.env` file should be included in `.gitignore`.


                                          📁 Project Structure

The project follows a standard Django structure.

    LSA-Service-Booking-Payment-Management-System/
    │
    ├── config/
    │   ├── __init__.py
    │   ├── settings.py
    │   ├── urls.py
    │   ├── asgi.py
    │   └── wsgi.py
    │
    ├── bookings/
    │   ├── migrations/
    │   ├── __init__.py
    │   ├── admin.py
    │   ├── apps.py
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   ├── urls.py
    │   └── tests.py
    │
    ├── templates/
    ├── static/
    │
    ├── manage.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md


# ⚙️ Installation and Setup

## Prerequisites

Install the following:

- Python 3.x
- MySQL
- Git
- pip
- Virtual Environment
- Postman (optional)


## 1. Clone the Repository

    git clone https://github.com/harshu-1310/LSA-Service-Booking-Payment-Management-System.git

Navigate to the project:

    cd LSA-Service-Booking-Payment-Management-System


## 2. Create Virtual Environment

Windows:

    python -m venv venv

Activate the environment:

    venv\Scripts\activate


## 3. Install Dependencies

    pip install -r requirements.txt

If required packages are not present in `requirements.txt`, install them using:

    pip install django
    pip install djangorestframework
    pip install djangorestframework-simplejwt
    pip install mysqlclient
    pip install python-dotenv
    pip install requests


# 🗃️ MySQL Database Setup

Create a MySQL database.

Example:

    CREATE DATABASE lsa_booking_db;

Configure the database connection in the Django settings/environment variables.

Example:

    DB_NAME=lsa_booking_db
    DB_USER=root
    DB_PASSWORD=your_password
    DB_HOST=localhost
    DB_PORT=3306


# 🔄 Run Migrations

Create migrations:

    python manage.py makemigrations

Apply migrations:

    python manage.py migrate


# 👤 Create Superuser

Create an administrator account:

    python manage.py createsuperuser

Follow the prompts to enter:

- Username
- Email
- Password


# ▶️ Run the Application

Start the Django development server:

    python manage.py runserver

The application will run at:

    http://127.0.0.1:8000/


# 🧪 Testing

Automated tests are included to verify the functionality of the backend.

Testing areas include:

### Success Cases

- Valid booking creation
- Valid LSA search
- Valid authentication
- Successful payment event

### Edge Cases

- Overlapping bookings
- Invalid time ranges
- Missing required fields
- Invalid LSA
- Invalid booking ID

### Failure Cases

- Unauthorized requests
- Invalid JWT token
- Invalid request payload
- Payment failure
- Invalid resources


## Run Django Tests

    python manage.py test

If Pytest is used:

    pytest


# 📋 Test Coverage

Example test scenarios:

| Test Case | Expected Result |
|-----------|-----------------|
| Valid booking request | Booking created |
| Missing required field | Validation error |
| Overlapping booking | Booking rejected |
| Invalid LSA | Error response |
| Valid LSA search | Matching LSAs returned |
| Invalid authentication | Unauthorized response |
| Payment success webhook | Payment/booking updated |
| Payment failure webhook | Failure status recorded |


# 🧩 Error Handling

The API uses appropriate HTTP status codes.

| Status Code | Meaning |
|-------------|---------|
| 200 | Successful request |
| 201 | Resource created |
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Resource not found |
| 409 | Booking conflict |
| 500 | Internal server error |

Example error response:

    {
        "error": "The selected LSA is already booked during this time."
    }


# 🌐 Third-Party Service Integration

The application can communicate with external/mock services using Python's `requests` library.

Example:

    import requests

    response = requests.post(
        external_service_url,
        json=payload,
        timeout=10
    )

External API calls should include:

- Timeout handling
- Exception handling
- Response validation
- Logging
- Error handling


# 📝 Logging

Logging can be used to track important application events such as:

- Booking creation
- Payment success
- Payment failure
- Invalid requests
- External API failures
- Database errors

Logging helps with debugging and monitoring while avoiding exposure of sensitive information.


# 🔄 Database Integrity

The booking system validates availability before creating a booking.

The logical flow is:

    Booking Request
          |
          v
    Validate Input
          |
          v
    Check Existing Booking
          |
          v
    Check Time Overlap
          |
          v
    Create Booking
          |
          v
    Save to Database

This helps maintain consistent booking data and prevents overlapping sessions.

# 🏛️ Design Decisions

## Why Python?

Python provides:

- Readable syntax
- Strong backend ecosystem
- Excellent database and API libraries
- Rapid development
- Good testing support

## Why Django?

Django provides:

- Mature web framework
- Built-in ORM
- Authentication
- Database migrations
- Admin interface
- Security features
- Structured project architecture

## Why Django REST Framework?

Django REST Framework provides:

- REST API support
- Serializers
- Request validation
- Authentication
- Permissions
- JSON responses
- Standard HTTP status handling

## Why MySQL?

MySQL provides:

- Relational database structure
- Foreign-key relationships
- Indexing
- Reliable data persistence
- Transaction support

# 📈 Performance Considerations

The application considers database performance through:

- Efficient relational modeling
- Appropriate indexing
- Database-level filtering
- `select_related()`
- `prefetch_related()`
- Avoiding unnecessary queries
- Avoiding N+1 query patterns

# 🤖 GitHub Actions / CI

A basic GitHub Actions workflow can automatically run tests whenever code is pushed or a pull request is created.

Example workflow:

    name: Django Tests

    on:
      push:
      pull_request:

    jobs:
      test:

        runs-on: ubuntu-latest

        steps:
          - name: Checkout repository
            uses: actions/checkout@v4

          - name: Set up Python
            uses: actions/setup-python@v5
            with:
              python-version: "3.x"

          - name: Install dependencies
            run: |
              pip install -r requirements.txt

          - name: Run tests
            run: |
              python manage.py test


# 🔧 Git Workflow

The project uses Git and GitHub for version control.

Basic workflow:

    git status

    git add .

    git commit -m "Update booking functionality"

    git push origin main

For feature development, separate branches can be used:

    main
      |
      +---- feature/booking-api
      |
      +---- feature/payment-webhook
      |
      +---- feature/lsa-search

This helps maintain a structured development workflow.


# 🔮 Future Enhancements

Potential future improvements include:

- Real payment gateway integration
- Email notifications
- SMS notifications
- Advanced LSA scheduling
- Calendar integration
- Role-based access control
- API rate limiting
- Docker containerization
- Cloud deployment
- Redis caching
- Celery background processing
- Advanced monitoring
- Swagger/OpenAPI documentation
- Booking history and reports
- Advanced analytics

                                                 🎯 Project Outcomes

This project demonstrates practical experience in:

- Python backend development
- Django
- Django REST Framework
- REST API development
- MySQL
- Django ORM
- Database design
- Query optimization
- JWT authentication
- API validation
- Booking conflict handling
- Payment webhook integration
- Automated testing
- Error handling
- Git and GitHub
- Backend documentation

# 📌 Requirements Coverage

| Requirement | Implementation |
|-------------|----------------|
| Python Backend | Django / Python |
| Relational Database | MySQL |
| Parent Entity | Implemented |
| LSA Entity | Implemented |
| Booking Entity | Implemented |
| Payment Entity | Implemented |
| REST APIs | Django REST Framework |
| Booking Validation | Implemented |
| Double-Booking Prevention | Implemented |
| LSA Search | Implemented |
| Query Optimization | Django ORM |
| Payment Webhook | Implemented |
| Authentication | JWT |
| Automated Testing | Test Suite |
| Version Control | Git / GitHub |
| Technical Documentation | README.
