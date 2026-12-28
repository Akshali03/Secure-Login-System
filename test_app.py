import unittest
import sqlite3
import tempfile

from pathlib import Path
from unittest.mock import patch
from contextlib import closing

from app import app, bcrypt


class SecureLoginTests(unittest.TestCase):

    def setUp(self):

        app.config["TESTING"] = True

        self.temp_dir = tempfile.TemporaryDirectory()

        self.db_path = Path(
            self.temp_dir.name
        ) / "test_users.db"

        self.db_patch = patch(
            "database.DATABASE_PATH",
            self.db_path
        )

        self.db_patch.start()

        from database import create_table

        create_table()

        self.client = app.test_client()

    def tearDown(self):

        self.db_patch.stop()

        self.temp_dir.cleanup()

    def register_user(self):

        return self.client.post(
            "/register",
            data={
                "full_name": "Test User",
                "email": "test@example.com",
                "password": "Test@123",
                "confirm_password": "Test@123"
            }
        )

    def login_user(self):

        return self.client.post(
            "/login",
            data={
                "email": "test@example.com",
                "password": "Test@123"
            }
        )

    def test_home_page(self):

        response = self.client.get("/")

        self.assertEqual(
            response.status_code,
            200
        )

    def test_login_page(self):

        response = self.client.get("/login")

        self.assertEqual(
            response.status_code,
            200
        )

    def test_register_page(self):

        response = self.client.get("/register")

        self.assertEqual(
            response.status_code,
            200
        )

    def test_dashboard_without_login(self):

        response = self.client.get("/dashboard")

        self.assertRedirectsToLogin(response)

    def assertRedirectsToLogin(
        self,
        response
    ):

        self.assertEqual(
            response.status_code,
            302
        )

        self.assertTrue(
            response.location.endswith("/login")
        )

    def test_invalid_login(self):

        response = self.client.post(
            "/login",
            data={
                "email": "nonexistent@example.com",
                "password": "Wrong@123"
            }
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            b"Invalid email or password.",
            response.data
        )

    def test_successful_registration(self):

        response = self.register_user()

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            b"Account created successfully!",
            response.data
        )

    def test_duplicate_email(self):

        self.register_user()

        response = self.register_user()

        self.assertIn(
            b"Email is already registered.",
            response.data
        )

    def test_password_is_hashed(self):

        self.register_user()

        # Database connection open karvu
        # Ane kaam puru thay pachi close karvu

        with closing(
            sqlite3.connect(self.db_path)
        ) as connection:

            row = connection.execute(
                """
                SELECT password_hash
                FROM users
                WHERE email = ?
                """,
                ("test@example.com",)
            ).fetchone()

        # Aa point par connection bandh thai gayu

        password_hash = row[0]

        # Password plain text ma store
        # thayo nathi teni checking

        self.assertNotEqual(
            password_hash,
            "Test@123"
        )

        # Stored hash original password
        # sathe match thay che ke nahi

        self.assertTrue(
            bcrypt.check_password_hash(
                password_hash,
                "Test@123"
            )
        )

    def test_successful_login(self):

        self.register_user()

        response = self.login_user()

        self.assertEqual(
            response.status_code,
            302
        )

        self.assertTrue(
            response.location.endswith("/dashboard")
        )

    def test_dashboard_after_login(self):

        self.register_user()

        self.login_user()

        response = self.client.get("/dashboard")

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            b"test@example.com",
            response.data
        )

    def test_logout(self):

        self.register_user()

        self.login_user()

        response = self.client.get("/logout")

        self.assertRedirectsToLogin(response)

        dashboard_response = self.client.get(
            "/dashboard"
        )

        self.assertRedirectsToLogin(
            dashboard_response
        )


if __name__ == "__main__":

    unittest.main()