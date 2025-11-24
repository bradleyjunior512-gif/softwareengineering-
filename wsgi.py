from app import create_app

# Create the WSGI application callable used by gunicorn and other servers.
app = create_app()
