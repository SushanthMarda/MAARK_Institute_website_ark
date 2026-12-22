# Mark MCEFRA - Injection Training Institute Website

A professional and responsive institute management website built with Django Framework, designed for Mark MCEFRA - an injection training institute where students learn about different injection activities used to regulate body activities.

## Features

### Authentication System
- User registration with full name, email, phone number, username, and password
- Secure user login using Django authentication
- Admin/superuser login with separate dashboard
- Secure logout functionality

### Admin Dashboard
- **Statistics Overview**: Display total users, events, and success stories
- **Motivational Quotes**: Random inspirational quotes for motivation
- **User Management**: View all registered users and delete accounts if needed
- **Event Management**: Add, edit, and delete events with images
- **Success Stories Management**: Add, edit, and delete student success stories
- **Coach Management**: Update coach information, institute vision and mission

### User Dashboard
- **Welcome Section**: Personalized greeting with user's name
- **About Coach**: Coach information, bio, and institute details
- **Events Section**: View ongoing and completed events with details
- **Success Stories**: Read about students who got jobs after training
- **Contact Section**: Coach contact details, email, phone, and address

### Public Pages
- **Home Page**: Hero section, features, event previews, success story previews
- **About Page**: Detailed information about the institute and coach
- **Events Page**: Categorized events (ongoing, upcoming, completed)
- **Success Stories Page**: All student success stories with achievements
- **Contact Page**: Contact information and office hours

## Technical Stack

- **Backend**: Django 5.0.1
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite (default Django database)
- **Authentication**: Django Authentication System
- **Image Handling**: Pillow for image processing
- **Static Files**: CSS and JavaScript for styling and interactivity

## Project Structure

```
Maark_website/
├── mark_mcefra/              # Main Django project directory
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── core/                    # Main application
│   ├── __init__.py
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── forms.py             # Django forms
│   ├── models.py            # Database models
│   ├── tests.py             # Unit tests
│   ├── urls.py              # App URL configuration
│   └── views.py             # View functions
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   ├── home.html            # Home page
│   ├── about.html           # About page
│   ├── events.html          # Events page
│   ├── success_stories.html # Success stories page
│   ├── contact.html         # Contact page
│   ├── login.html           # Login page
│   ├── register.html        # Registration page
│   ├── admin_dashboard.html # Admin dashboard
│   ├── user_dashboard.html  # User dashboard
│   ├── event_form.html      # Event add/edit form
│   ├── story_form.html      # Success story add/edit form
│   └── coach_form.html      # Coach management form
├── static/                  # Static files
│   ├── css/
│   │   └── style.css        # Main stylesheet
│   └── js/
│       └── script.js        # JavaScript for interactivity
├── media/                   # User uploaded images
│   ├── coach_images/
│   ├── event_images/
│   └── success_images/
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Steps

1. **Clone or download the project**
   ```bash
   cd Maark_website
   ```

2. **Create a virtual environment (recommended)**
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

4. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (admin account)**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to enter username, email, and password.

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the website**
   - Open your browser and go to: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Usage

### For Admins

1. **Login as Admin**
   - Use the superuser credentials created during installation
   - Access the admin dashboard at `/admin-dashboard/`

2. **Manage Users**
   - View all registered users
   - Delete users if unusual behavior is detected

3. **Manage Events**
   - Add new events with title, description, date, image, and status
   - Edit existing events
   - Delete events

4. **Manage Success Stories**
   - Add success stories with student name, achievement, description, and image
   - Edit existing stories
   - Delete stories

5. **Manage Coach Information**
   - Update coach details, bio, vision, mission, and contact information

### For Students/Users

1. **Register**
   - Click "Register" on the homepage
   - Fill in the registration form with required details
   - Submit the form to create an account

2. **Login**
   - Use your username and password to login
   - Access your personal dashboard

3. **View Dashboard**
   - See coach information and institute details
   - View ongoing and completed events
   - Read success stories of other students
   - Access contact information

4. **Logout**
   - Click "Logout" button to securely logout

## Database Models

### UserProfile
- Extends Django's User model
- Fields: full_name, phone_number, created_at

### Coach
- Coach information and institute details
- Fields: name, designation, bio, image, vision, mission, email, phone, address

### Event
- Institute events
- Fields: title, description, date, image, status (ongoing/completed/upcoming)

### SuccessStory
- Student success stories
- Fields: student_name, achievement, description, image, created_at

## Features Highlights

### Responsive Design
- Mobile-friendly layout
- Adaptive navigation with hamburger menu
- Optimized for all screen sizes

### Modern UI/UX
- Clean and professional interface
- Smooth animations and transitions
- Hover effects on cards and buttons
- Color-coded status badges

### Security
- Django's built-in authentication system
- CSRF protection on all forms
- Secure password handling
- Admin-only access to management features

### Easy Maintenance
- Clean folder structure
- Beginner-friendly code with comments
- Modular design for easy updates
- Django admin panel for quick data management

## Customization

### Changing Colors
Edit the CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #2563eb;
    --secondary-color: #64748b;
    /* ... other colors */
}
```

### Adding New Pages
1. Create a new HTML template in `templates/`
2. Add a view function in `core/views.py`
3. Add the URL pattern in `core/urls.py`

### Modifying Models
1. Edit `core/models.py`
2. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

## Troubleshooting

### Static files not loading
- Ensure `DEBUG = True` in `mark_mcefra/settings.py`
- Run `python manage.py collectstatic` for production

### Images not uploading
- Check that `MEDIA_ROOT` and `MEDIA_URL` are properly configured in settings
- Ensure the `media` directory exists and has write permissions

### Database errors
- Delete `db.sqlite3` and run migrations again
- Ensure all migrations are applied: `python manage.py migrate`

## Deployment

For production deployment:

1. Set `DEBUG = False` in settings
2. Configure `ALLOWED_HOSTS`
3. Use a production database (PostgreSQL recommended)
4. Set up static file serving
5. Configure a web server (Nginx) and WSGI server (Gunicorn)
6. Set environment variables for sensitive data (SECRET_KEY, etc.)

## License

This project is created for educational purposes for Mark MCEFRA Institute.

## Support

For issues or questions, please contact the institute administration.

## Credits

- Built with Django Framework
- Icons by Font Awesome
- Design inspired by modern educational institute websites

---

**Note**: This is a beginner-friendly Django project designed for easy maintenance and scalability. All code includes comments for better understanding.
