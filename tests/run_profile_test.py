import os
import sys

# Ensure repository root is importable as a package
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from app import create_app, db
from app.models import User


def run_test():
    app = create_app({
        'TESTING': True,
        'WTF_CSRF_ENABLED': False,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'
    })

    with app.app_context():
        db.create_all()
        user = User(username='tester', email='tester@example.com')
        user.set_password('password')
        db.session.add(user)
        db.session.commit()
        user_id = user.id

    client = app.test_client()

    # Log in
    rv = client.post('/login', data={'username_or_email': 'tester', 'password': 'password'}, follow_redirects=True)
    print('Login status:', rv.status_code)

    # Attempt to update profile
    try:
        rv = client.post(f'/user/{user_id}/edit', data={
            'full_name': 'Tester User',
            'email': 'tester@example.com',
            'bio': 'Updated bio from test'
        }, follow_redirects=True)
        print('Edit status:', rv.status_code)
        if rv.status_code != 200:
            print('Response data:', rv.data.decode(errors='replace')[:1000])
    except Exception:
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    run_test()
