# Demo Walkthrough

1. Create and activate a Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Start the app with `py run.py` (Windows) or `python run.py`.
4. Open `http://127.0.0.1:5000/` in a browser.
5. Visit Login and use the local demo credentials shown on the login page.
6. Open the dashboard and confirm that it is available after login.
7. Log out, then revisit `/dashboard`; the app should return an unauthorized response.
8. While logged in as the demo user, visit `/admin`; the app should deny access because the account has the `user` role.
9. Run `pytest` in a separate terminal and record the actual result.

Do not expose the local demo credentials as real account credentials. This project is for localhost learning only.
