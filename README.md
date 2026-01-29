# Demo Shop - Product Catalog Web Application

A simple e-commerce product catalog built with Flask and PostgreSQL, featuring a customer-facing shop and admin interface for product management.

## Features

### Customer Shop
- Browse products with images, descriptions, and pricing
- Clean, responsive grid layout
- Stock availability filtering (only shows in-stock items)

### Admin Interface
- Secure login system
- Add new products with name, price, description, and image URL
- Edit existing products
- Toggle stock availability
- Delete products
- View all products (including out-of-stock items)

### Technical Features
- PostgreSQL database with automatic schema creation
- Docker containerization with multi-service setup
- pgAdmin integration for database management
- Session-based authentication
- Environment-based configuration

## Tech Stack

- **Backend**: Python 3.12, Flask 3.0.3
- **Database**: PostgreSQL 16
- **ORM**: SQLAlchemy 2.0.32
- **Containerization**: Docker & Docker Compose
- **Database Admin**: pgAdmin 4

## Quick Start

### Prerequisites
- Docker and Docker Compose installed on your system

### Running the Application

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <repo-name>
   ```

2. Start the application:
   ```bash
   docker-compose up -d
   ```

3. Access the application:
   - **Shop**: http://localhost:8080
   - **Admin Panel**: http://localhost:8080/admin/login
   - **pgAdmin**: http://localhost:5050

### Default Credentials

**Admin Login:**
- Username: `admin`
- Password: `adminpw`

**pgAdmin:**
- Email: `admin@example.com`
- Password: `adminpw`

## Project Structure

```
.
├── docker-compose.yaml          # Multi-service Docker setup
├── web/
│   ├── Dockerfile              # Python web app container
│   ├── app.py                  # Main Flask application
│   ├── requirements.txt        # Python dependencies
│   └── templates/
│       ├── shop.html          # Customer shop interface
│       ├── admin.html         # Product management interface
│       └── admin_login.html   # Admin authentication
```

## Environment Variables

The application uses the following environment variables (configured in docker-compose.yaml):

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql+psycopg2://catalog:catalogpw@db:5432/catalog` |
| `ADMIN_USER` | Admin username | `admin` |
| `ADMIN_PASSWORD` | Admin password | `adminpw` |
| `FLASK_SECRET_KEY` | Flask session secret | `dev-secret-change-me` |

## Database Schema

The application automatically creates a `products` table with the following structure:

```sql
CREATE TABLE products (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  price_cents INTEGER NOT NULL DEFAULT 0,
  description TEXT NOT NULL DEFAULT '',
  image_url TEXT NOT NULL DEFAULT '',
  in_stock BOOLEAN NOT NULL DEFAULT TRUE
);
```

## API Endpoints

### Public Routes
- `GET /` - Shop homepage (displays in-stock products)

### Admin Routes (requires authentication)
- `GET /admin/login` - Admin login page
- `POST /admin/login` - Process admin login
- `POST /admin/logout` - Admin logout
- `GET /admin` - Admin dashboard
- `POST /admin/add` - Add new product
- `POST /admin/update/<id>` - Update existing product
- `POST /admin/delete/<id>` - Delete product

## Development

### Local Development Setup

1. Install Python dependencies:
   ```bash
   cd web
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export DATABASE_URL="postgresql+psycopg2://catalog:catalogpw@localhost:5432/catalog"
   export ADMIN_USER="admin"
   export ADMIN_PASSWORD="adminpw"
   export FLASK_SECRET_KEY="dev-secret-change-me"
   ```

3. Run the Flask app:
   ```bash
   python app.py
   ```

### Docker Development

For development with Docker:
```bash
docker-compose up --build
```

To view logs:
```bash
docker-compose logs -f web
```

## Security Notes

⚠️ **This is a demo application** - Please note:

- Default credentials are hardcoded for demo purposes
- Flask secret key should be changed in production
- No HTTPS configuration included
- No input validation beyond basic checks
- No rate limiting or CSRF protection

For production use, implement proper security measures including:
- Strong, unique passwords
- HTTPS/TLS encryption
- Input validation and sanitization
- CSRF protection
- Rate limiting
- Proper session management

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is provided as-is for demonstration purposes.