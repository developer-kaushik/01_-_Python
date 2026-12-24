"""
🐍 Python Firebase Admin — Runnable Learning Lab

Run: python -X utf8 firebase_admin_example.py
Python: 3.11+

Topics:
01. Initialize a named offline app
02. Build a message without sending

Anonymous credentials sirf offline construction ke liye hain. Named app delete kiya jata hai; notifications send nahi hoti. Real service credentials environment mein configure karo.
"""

from __future__ import annotations


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. INITIALIZE A NAMED OFFLINE APP
# ============================================================

def demo_01() -> None:
    section('01 🧪 Initialize a named offline app')
    import firebase_admin
    from firebase_admin import credentials
    class LocalCredential(credentials.Base):
        def get_credential(self):
            from google.auth.credentials import AnonymousCredentials
            return AnonymousCredentials()

    app = firebase_admin.initialize_app(LocalCredential(), {"projectId": "demo-learning"}, name="python-learning-lab")
    try:
        print(app.name, app.project_id)
    finally:
        firebase_admin.delete_app(app)


# ============================================================
# 02. BUILD A MESSAGE WITHOUT SENDING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Build a message without sending')
    from firebase_admin import messaging
    message = messaging.Message(notification=messaging.Notification(title="Python", body="Practice today"), topic="learning")
    print(message.notification.title, message.topic)
    # messaging.send(message) requires real credentials and contacts Firebase.


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install firebase-admin")
        raise SystemExit(1) from error
