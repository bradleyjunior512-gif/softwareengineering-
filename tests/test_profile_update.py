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

        # Create a user to test with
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
        print('Edit response length:', len(rv.data))
    except Exception as e:
        print('Exception during profile update:')
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    run_test()
