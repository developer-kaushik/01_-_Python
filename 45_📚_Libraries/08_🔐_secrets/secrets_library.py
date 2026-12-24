"""
🐍 Python `secrets` Library — Complete One-File Master Lab

Run:
    python secrets_library.py

Covers:
- secrets module basics
- SystemRandom-style cryptographic randomness
- random_bytes with token_bytes()
- token_hex()
- token_urlsafe()
- compare_digest()
- randbelow()
- randbits()
- choice()
- secure password generation
- OTP generation
- verification codes
- API key / session token patterns
- reset-token patterns
- URL-safe tokens
- entropy intuition
- secure vs insecure randomness
- why random.py is different
- secure secret storage guidance
- common mistakes
- output prediction
- production-style examples

⚠️ This script demonstrates patterns. Do not print real production secrets
into logs, terminals, source control, or monitoring systems.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
import string
from dataclasses import dataclass
from typing import Final


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def show(label: str, value: object) -> None:
    print(f"{label:<42} → {value!r}")


def mask(value: str, visible: int = 4) -> str:
    if not value:
        return "<empty>"

    if len(value) <= visible * 2:
        return "*" * len(value)

    return (
        value[:visible]
        + "…" +
        value[-visible:]
    )


def attempt(label: str, fn) -> None:
    try:
        show(label, fn())
    except Exception as exc:
        print(
            f"{label:<42} → "
            f"{type(exc).__name__}: {exc}"
        )


# ============================================================
# 01. MODULE BASICS
# ============================================================

def basics_demo() -> None:
    section("01 🔐 secrets Module Basics")

    show("module", secrets.__name__)
    show("module doc available", bool(secrets.__doc__))
    show("token_bytes callable", callable(secrets.token_bytes))
    show("token_hex callable", callable(secrets.token_hex))
    show("token_urlsafe callable", callable(secrets.token_urlsafe))
    show("randbelow callable", callable(secrets.randbelow))
    show("randbits callable", callable(secrets.randbits))
    show("choice callable", callable(secrets.choice))
    show("compare_digest callable", callable(secrets.compare_digest))


# ============================================================
# 02. TOKEN BYTES
# ============================================================

def token_bytes_demo() -> None:
    section("02 🧱 token_bytes()")

    default_value = secrets.token_bytes()
    short_value = secrets.token_bytes(8)
    larger_value = secrets.token_bytes(32)

    show("default token byte length", len(default_value))
    show("8-byte token length", len(short_value))
    show("32-byte token length", len(larger_value))
    show("8-byte token masked", mask(short_value.hex()))
    show("32-byte token masked", mask(larger_value.hex()))

    print(
        "\n🧠 token_bytes() returns random bytes suitable for secrets."
    )


# ============================================================
# 03. TOKEN HEX
# ============================================================

def token_hex_demo() -> None:
    section("03 🔢 token_hex()")

    values = [
        secrets.token_hex(8),
        secrets.token_hex(16),
        secrets.token_hex(32),
    ]

    for value in values:
        print(
            f"length={len(value):>2} chars → {mask(value)}"
        )

    print(
        "\n📌 Hex output uses two text characters per random byte."
    )


# ============================================================
# 04. TOKEN URLSAFE
# ============================================================

def token_urlsafe_demo() -> None:
    section("04 🌐 token_urlsafe()")

    values = [
        secrets.token_urlsafe(8),
        secrets.token_urlsafe(16),
        secrets.token_urlsafe(32),
    ]

    for value in values:
        print(
            f"length={len(value):>2} chars → {mask(value)}"
        )

    print(
        "\n📌 URL-safe tokens are useful in links, sessions, reset URLs, etc."
    )


# ============================================================
# 05. RANDOM INTEGER BELOW LIMIT
# ============================================================

def randbelow_demo() -> None:
    section("05 🎯 randbelow()")

    upper_bound = 10

    values = [
        secrets.randbelow(upper_bound)
        for _ in range(10)
    ]

    show("upper bound", upper_bound)
    show("samples", values)
    show(
        "all values < bound",
        all(value < upper_bound for value in values),
    )


# ============================================================
# 06. RAND BELOW EDGE CASES
# ============================================================

def randbelow_edge_demo() -> None:
    section("06 🚨 randbelow() Edge Cases")

    attempt(
        "randbelow(1)",
        lambda: secrets.randbelow(1),
    )

    attempt(
        "randbelow(0)",
        lambda: secrets.randbelow(0),
    )

    attempt(
        "randbelow(-1)",
        lambda: secrets.randbelow(-1),
    )


# ============================================================
# 07. RANDOM BITS
# ============================================================

def randbits_demo() -> None:
    section("07 🧮 randbits()")

    for bits in [1, 4, 8, 16, 32, 64]:
        value = secrets.randbits(bits)

        print(
            f"{bits:>2} bits → value={value} "
            f"| bit_length={value.bit_length()}"
        )


# ============================================================
# 08. SECURE CHOICE
# ============================================================

def choice_demo() -> None:
    section("08 🎲 choice()")

    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

    code = "".join(
        secrets.choice(alphabet)
        for _ in range(8)
    )

    show("alphabet", alphabet)
    show("generated code", code)


# ============================================================
# 09. PASSWORD ALPHABET
# ============================================================

LOWERCASE: Final[str] = string.ascii_lowercase
UPPERCASE: Final[str] = string.ascii_uppercase
DIGITS: Final[str] = string.digits
SPECIALS: Final[str] = "!@#$%^&*()-_=+[]{}"
PASSWORD_ALPHABET: Final[str] = (
    LOWERCASE
    + UPPERCASE
    + DIGITS
    + SPECIALS
)


def password_demo() -> None:
    section("09 🔑 Secure Password Generation")

    length = 20

    password = "".join(
        secrets.choice(PASSWORD_ALPHABET)
        for _ in range(length)
    )

    show("password length", len(password))
    show("password", mask(password, 3))

    print(
        "⚠️ Never print real generated passwords in production logs."
    )


# ============================================================
# 10. PASSWORD WITH CHARACTER CLASS REQUIREMENTS
# ============================================================

def structured_password(length: int = 20) -> str:
    if length < 4:
        raise ValueError(
            "length must be at least 4"
        )

    required = [
        secrets.choice(LOWERCASE),
        secrets.choice(UPPERCASE),
        secrets.choice(DIGITS),
        secrets.choice(SPECIALS),
    ]

    remaining = [
        secrets.choice(PASSWORD_ALPHABET)
        for _ in range(length - len(required))
    ]

    characters = required + remaining

    # Secure shuffle using repeated randbelow().
    # We avoid random.shuffle() because random is not intended for secrets.
    for index in range(len(characters) - 1, 0, -1):
        swap_index = secrets.randbelow(index + 1)
        characters[index], characters[swap_index] = (
            characters[swap_index],
            characters[index],
        )

    return "".join(characters)


def structured_password_demo() -> None:
    section("10 🧩 Password with Character Requirements")

    password = structured_password(24)

    show("length", len(password))
    show("contains lowercase", any(c in LOWERCASE for c in password))
    show("contains uppercase", any(c in UPPERCASE for c in password))
    show("contains digit", any(c in DIGITS for c in password))
    show("contains special", any(c in SPECIALS for c in password))
    show("password masked", mask(password, 4))


# ============================================================
# 11. OTP
# ============================================================

def generate_otp(length: int = 6) -> str:
    if length <= 0:
        raise ValueError(
            "OTP length must be positive"
        )

    digits = string.digits

    return "".join(
        secrets.choice(digits)
        for _ in range(length)
    )


def otp_demo() -> None:
    section("11 📱 One-Time Password / Verification Code")

    otp = generate_otp(6)

    show("OTP length", len(otp))
    show("OTP", otp)

    print(
        "\n⚠️ A random OTP generator is not the same thing as a complete "
        "TOTP/HOTP implementation."
    )


# ============================================================
# 12. ALPHANUMERIC CODE
# ============================================================

def generate_alphanumeric_code(length: int = 12) -> str:
    alphabet = (
        string.ascii_uppercase
        + string.digits
    )

    return "".join(
        secrets.choice(alphabet)
        for _ in range(length)
    )


def alphanumeric_demo() -> None:
    section("12 🪪 Alphanumeric Code")

    code = generate_alphanumeric_code(16)

    show("code", code)
    show("length", len(code))


# ============================================================
# 13. SESSION TOKEN
# ============================================================

def session_token_demo() -> None:
    section("13 🪪 Session Token Pattern")

    token = secrets.token_urlsafe(32)

    show("token", mask(token, 6))
    show("token length", len(token))

    print(
        """
Typical flow:

login
   ↓
generate cryptographically random session token
   ↓
store token/server-side session mapping
   ↓
send token to client
   ↓
validate token on future requests
"""
    )


# ============================================================
# 14. PASSWORD RESET TOKEN
# ============================================================

def reset_token_demo() -> None:
    section("14 🔄 Password Reset Token")

    reset_token = secrets.token_urlsafe(32)

    show("reset token", mask(reset_token, 6))

    print(
        """
Production design:

1. Generate high-entropy random token.
2. Store a secure representation server-side.
3. Associate token with user + expiration + purpose.
4. Send token through the reset link.
5. Verify token.
6. Enforce expiry and single-use behavior.
7. Invalidate after successful password reset.
"""
    )


# ============================================================
# 15. API KEY PATTERN
# ============================================================

def api_key_demo() -> None:
    section("15 🔌 API Key Pattern")

    random_part = secrets.token_urlsafe(32)
    api_key = "ak_" + random_part

    show("API key", mask(api_key, 7))

    print(
        "\n📌 Prefixes such as `ak_` can help identify key types "
        "without exposing the secret itself."
    )


# ============================================================
# 16. INVITATION TOKEN
# ============================================================

def invitation_demo() -> None:
    section("16 ✉️ Invitation Token")

    invitation_token = secrets.token_urlsafe(24)

    show(
        "invitation token",
        mask(invitation_token, 5),
    )


# ============================================================
# 17. COMPARE DIGEST
# ============================================================

def compare_digest_demo() -> None:
    section("17 🛡️ compare_digest()")

    expected = "correct-secret"
    provided_good = "correct-secret"
    provided_bad = "wrong-secret"

    show(
        "good comparison",
        secrets.compare_digest(
            expected,
            provided_good,
        ),
    )

    show(
        "bad comparison",
        secrets.compare_digest(
            expected,
            provided_bad,
        ),
    )

    print(
        """
🧠 compare_digest() is designed for safer equality checks
when comparing sensitive strings/bytes, reducing timing side-channel risk
compared with naive application-level string comparison patterns.
"""
    )


# ============================================================
# 18. BYTE COMPARISON
# ============================================================

def bytes_compare_demo() -> None:
    section("18 🔐 compare_digest() with Bytes")

    expected = secrets.token_bytes(32)
    provided = bytes(expected)

    show(
        "same bytes",
        secrets.compare_digest(
            expected,
            provided,
        ),
    )

    modified = bytearray(expected)
    modified[-1] ^= 1

    show(
        "modified bytes",
        secrets.compare_digest(
            expected,
            bytes(modified),
        ),
    )


# ============================================================
# 19. SECRET TOKEN HASHING
# ============================================================

def token_hash(token: str) -> str:
    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()


def token_hash_demo() -> None:
    section("19 🧪 Hashing a Secret Token for Storage")

    token = secrets.token_urlsafe(32)
    digest = token_hash(token)

    show("raw token", mask(token, 6))
    show("SHA-256 digest", mask(digest, 8))

    print(
        """
A common design is:
    random secret generated once
    ↓
store a one-way digest server-side
    ↓
present raw token only to the client at issuance time

The exact storage scheme depends on the token threat model and application.
"""
    )


# ============================================================
# 20. HMAC VERIFICATION PATTERN
# ============================================================

def hmac_signature_demo() -> None:
    section("20 🔏 HMAC Signature + compare_digest")

    secret_key = secrets.token_bytes(32)
    message = b"important-payload"

    signature = hmac.new(
        secret_key,
        message,
        hashlib.sha256,
    ).hexdigest()

    received_signature = signature

    valid = secrets.compare_digest(
        signature,
        received_signature,
    )

    show(
        "signature",
        mask(signature, 8),
    )
    show("valid signature", valid)


# ============================================================
# 21. SECURE SHUFFLE IDEA
# ============================================================

def secure_shuffle(items: list[str]) -> None:
    for index in range(
        len(items) - 1,
        0,
        -1,
    ):
        swap_index = secrets.randbelow(
            index + 1
        )

        items[index], items[swap_index] = (
            items[swap_index],
            items[index],
        )


def secure_shuffle_demo() -> None:
    section("21 🔀 Secure Shuffle Pattern")

    items = list("ABCDE")

    show("before", items)

    secure_shuffle(items)

    show("after", items)

    print(
        "\n📌 This uses secrets.randbelow() for the random indices."
    )


# ============================================================
# 22. SECURE DRAW
# ============================================================

def secure_draw_demo() -> None:
    section("22 🎰 Secure Random Draw")

    pool = [
        "red",
        "blue",
        "green",
        "yellow",
        "purple",
    ]

    selected = secrets.choice(pool)

    show("pool", pool)
    show("selected", selected)


# ============================================================
# 23. LOTTERY-LIKE SAMPLE
# ============================================================

def unique_secure_numbers(
    count: int,
    start: int,
    stop: int,
) -> list[int]:
    if count < 0:
        raise ValueError(
            "count must not be negative"
        )

    if start > stop:
        raise ValueError(
            "start must be <= stop"
        )

    available = list(range(start, stop + 1))

    if count > len(available):
        raise ValueError(
            "count exceeds population"
        )

    secure_shuffle(
        [str(value) for value in []]
    )

    selected: list[int] = []

    for _ in range(count):
        index = secrets.randbelow(len(available))
        selected.append(
            available.pop(index)
        )

    return selected


def unique_numbers_demo() -> None:
    section("23 🎟️ Secure Unique Number Selection")

    values = unique_secure_numbers(
        count=5,
        start=1,
        stop=50,
    )

    show("selected numbers", values)


# ============================================================
# 24. TOKEN ENCODING PIPELINE
# ============================================================

def encoding_pipeline_demo() -> None:
    section("24 🔄 Bytes → Hex / Base64 / URL-Safe")

    raw = secrets.token_bytes(16)

    hex_value = raw.hex()
    urlsafe_value = secrets.token_urlsafe(16)
    b64_value = base64.urlsafe_b64encode(
        raw
    ).decode("ascii")

    show("raw bytes length", len(raw))
    show("hex", mask(hex_value, 6))
    show("urlsafe", mask(urlsafe_value, 6))
    show("base64-url", mask(b64_value, 6))


# ============================================================
# 25. ENTROPY INTUITION
# ============================================================

def entropy_demo() -> None:
    section("25 🧠 Entropy Intuition")

    bits = [
        8,
        16,
        32,
        64,
        128,
        256,
    ]

    for value in bits:
        possible_values = 2 ** value

        print(
            f"{value:>3} bits → "
            f"{possible_values.bit_length() - 1 if possible_values else 0} "
            f"effective bit capacity"
        )

    print(
        """
General principle:
more independent random bits
        ↓
more possible token values
        ↓
harder brute-force search

The required entropy depends on the threat model.
"""
    )


# ============================================================
# 26. TOKEN LENGTH VS BYTES
# ============================================================

def token_length_demo() -> None:
    section("26 📏 Token Length vs Entropy")

    for nbytes in [8, 16, 24, 32]:
        token = secrets.token_hex(nbytes)

        print(
            f"{nbytes:>2} random bytes "
            f"→ {len(token):>2} hex characters "
            f"→ {nbytes * 8:>3} bits"
        )


# ============================================================
# 27. WHY random.py IS DIFFERENT
# ============================================================

def secure_vs_pseudo_demo() -> None:
    section("27 ⚖️ secrets vs random")

    print(
        """
random:
    general-purpose pseudo-random number generation
    useful for simulations, games, sampling, etc.
    NOT intended for security-sensitive secrets.

secrets:
    designed for generating cryptographically strong random values
    suitable for passwords, tokens, authentication secrets, etc.

Golden rule:
security-sensitive randomness → secrets
simulation/game randomness → random
"""
    )


# ============================================================
# 28. SESSION ID MODEL
# ============================================================

@dataclass(frozen=True)
class SessionToken:
    token: str

    @classmethod
    def generate(cls) -> "SessionToken":
        return cls(
            token=secrets.token_urlsafe(32)
        )

    def masked(self) -> str:
        return mask(self.token, 6)


def session_dataclass_demo() -> None:
    section("28 🧩 SessionToken Dataclass")

    session = SessionToken.generate()

    show("session", session)
    show("masked token", session.masked())


# ============================================================
# 29. ONE-TIME TOKEN MODEL
# ============================================================

@dataclass(frozen=True)
class OneTimeToken:
    value: str

    @classmethod
    def generate(cls) -> "OneTimeToken":
        return cls(
            value=secrets.token_urlsafe(32)
        )


def one_time_token_demo() -> None:
    section("29 ☝️ One-Time Token Model")

    token = OneTimeToken.generate()

    show(
        "one-time token",
        mask(token.value, 6),
    )


# ============================================================
# 30. SECRET FIELD VALIDATION
# ============================================================

def validate_secret(
    expected: str,
    provided: str,
) -> bool:
    return secrets.compare_digest(
        expected,
        provided,
    )


def validation_demo() -> None:
    section("30 ✅ Secret Validation")

    expected = "server-secret"
    good = "server-secret"
    bad = "client-secret"

    show(
        "good",
        validate_secret(expected, good),
    )
    show(
        "bad",
        validate_secret(expected, bad),
    )


# ============================================================
# 31. API TOKEN VALIDATION MODEL
# ============================================================

def api_token_validation_demo() -> None:
    section("31 🌐 API Token Validation Model")

    issued_token = secrets.token_urlsafe(32)

    candidates = [
        issued_token,
        "definitely-wrong-token",
    ]

    for candidate in candidates:
        valid = secrets.compare_digest(
            issued_token,
            candidate,
        )

        print(
            f"candidate={mask(candidate, 5):<18} "
            f"valid={valid}"
        )


# ============================================================
# 32. URL RESET LINK
# ============================================================

def reset_link_demo() -> None:
    section("32 🔗 Password Reset Link")

    token = secrets.token_urlsafe(32)

    link = (
        "https://example.com/reset?token="
        + token
    )

    # Display only masked token in a teaching/demo script.
    safe_display = (
        "https://example.com/reset?token="
        + mask(token, 6)
    )

    show("reset link", safe_display)

    print(
        "\n⚠️ Never log the raw reset URL in production."
    )


# ============================================================
# 33. INVITE LINK
# ============================================================

def invite_link_demo() -> None:
    section("33 📩 Invitation Link")

    token = secrets.token_urlsafe(24)

    link = (
        "https://example.com/invite/"
        + token
    )

    show(
        "invite link",
        "https://example.com/invite/" + mask(token, 5),
    )


# ============================================================
# 34. MAGIC LOGIN LINK
# ============================================================

def magic_login_demo() -> None:
    section("34 ✨ Magic Login Link Pattern")

    token = secrets.token_urlsafe(32)

    show(
        "magic link",
        "https://example.com/login/magic?token="
        + mask(token, 6),
    )

    print(
        """
Production checklist:
    - high-entropy token
    - short expiration window
    - single use
    - revoke after login
    - HTTPS only
    - avoid leaking through analytics/logs/referrers
"""
    )


# ============================================================
# 35. PASSWORD RESET RECORD
# ============================================================

@dataclass(frozen=True)
class PasswordResetRecord:
    user_id: int
    token_digest: str
    purpose: str = "password_reset"


def create_reset_record(
    user_id: int,
) -> tuple[str, PasswordResetRecord]:
    raw_token = secrets.token_urlsafe(32)

    record = PasswordResetRecord(
        user_id=user_id,
        token_digest=token_hash(raw_token),
    )

    return raw_token, record


def reset_record_demo() -> None:
    section("35 🗃️ Reset Token Storage Pattern")

    raw_token, record = create_reset_record(12345)

    show("raw token", mask(raw_token, 6))
    show("record", record)

    print(
        """
The raw token is what the client receives.
The stored record contains only the digest in this example.
"""
    )


# ============================================================
# 36. SECURE RANDOM UUID-LIKE IDEA
# ============================================================

def random_identifier_demo() -> None:
    section("36 🆔 Secure Random Identifier")

    raw = secrets.token_bytes(16)

    # This is a random identifier demonstration, not a UUID implementation.
    identifier = base64.urlsafe_b64encode(
        raw
    ).decode("ascii").rstrip("=")

    show(
        "identifier",
        identifier,
    )


# ============================================================
# 37. NONCE-LIKE VALUE
# ============================================================

def nonce_demo() -> None:
    section("37 🔢 Nonce / Unique Random Value")

    nonce = secrets.token_bytes(16)

    show("nonce length", len(nonce))
    show("nonce", mask(nonce.hex(), 6))

    print(
        """
A nonce is generally intended to be used only once in a protocol.
Whether randomness alone is sufficient depends on the protocol.
"""
    )


# ============================================================
# 38. CSRF-STYLE RANDOM VALUE
# ============================================================

def csrf_demo() -> None:
    section("38 🛡️ CSRF-Style Random Token Pattern")

    csrf_token = secrets.token_urlsafe(32)

    show(
        "CSRF token",
        mask(csrf_token, 6),
    )

    print(
        "\n📌 The exact CSRF defense architecture depends on the web framework and cookie/session model."
    )


# ============================================================
# 39. RANDOM COOKIE VALUE
# ============================================================

def cookie_demo() -> None:
    section("39 🍪 Secure Cookie Value Pattern")

    cookie_value = secrets.token_urlsafe(32)

    show(
        "cookie value",
        mask(cookie_value, 6),
    )

    print(
        "\n⚠️ Cookie security also involves Secure, HttpOnly, SameSite, expiry, domain/path, and TLS."
    )


# ============================================================
# 40. SECRET FROM RANDOM BYTES
# ============================================================

def secret_from_bytes_demo() -> None:
    section("40 🧬 Secret from Random Bytes")

    raw = secrets.token_bytes(32)

    show("random byte count", len(raw))
    show("bit count", len(raw) * 8)
    show("hex representation", mask(raw.hex(), 8))
    show(
        "base64-url representation",
        mask(
            base64.urlsafe_b64encode(raw)
            .decode("ascii")
            .rstrip("="),
            8,
        ),
    )


# ============================================================
# 41. REPRODUCIBILITY WARNING
# ============================================================

def reproducibility_demo() -> None:
    section("41 🚨 No Seed-Based Reproducibility")

    print(
        """
For security-sensitive values, reproducibility is generally NOT the goal.

Do not design production authentication tokens around:
    fixed seed
    predictable seed
    timestamp seed
    username seed
    incremental counter + weak randomness

Use cryptographically strong randomness instead.
"""
    )


# ============================================================
# 42. TIMESTAMP IS NOT A SECRET
# ============================================================

def timestamp_mistake_demo() -> None:
    section("42 ❌ Timestamp Is Not a Secret")

    import time

    timestamp = int(time.time())

    show("current timestamp", timestamp)

    print(
        """
A timestamp can be useful metadata,
but it does not provide the unpredictability expected from a secure token.
"""
    )


# ============================================================
# 43. USERNAME + SECRET MISTAKE
# ============================================================

def predictable_secret_demo() -> None:
    section("43 ❌ Predictable Token Mistake")

    username = "alice"

    bad_token = (
        username
        + "-"
        + str(2026)
    )

    good_token = secrets.token_urlsafe(32)

    show("bad token pattern", bad_token)
    show("good token", mask(good_token, 6))

    print(
        "\n🧠 Secret tokens need unpredictability, not just uniqueness."
    )


# ============================================================
# 44. TOKEN EQUALITY
# ============================================================

def equality_demo() -> None:
    section("44 ⚖️ Equality + compare_digest")

    a = "same-secret"
    b = "same-secret"
    c = "different-secret"

    show("a == b", a == b)
    show("a == c", a == c)

    show(
        "compare_digest(a,b)",
        secrets.compare_digest(a, b),
    )
    show(
        "compare_digest(a,c)",
        secrets.compare_digest(a, c),
    )


# ============================================================
# 45. TOKEN UNIQUENESS SAMPLE
# ============================================================

def uniqueness_demo() -> None:
    section("45 🧪 Token Uniqueness Sample")

    tokens = {
        secrets.token_urlsafe(16)
        for _ in range(1000)
    }

    show("generated tokens", 1000)
    show("unique tokens", len(tokens))
    show(
        "all unique in this sample",
        len(tokens) == 1000,
    )

    print(
        "\n⚠️ A collision-free sample does not mathematically prove impossibility of collision."
    )


# ============================================================
# 46. TOKEN SIZE SELECTION
# ============================================================

def token_size_demo() -> None:
    section("46 📐 Token Size Selection")

    sizes = {
        "small": 16,
        "strong": 32,
        "larger": 64,
    }

    for name, size in sizes.items():
        token = secrets.token_urlsafe(size)

        print(
            f"{name:<8} "
            f"random_bytes={size:<2} "
            f"entropy_bits={size * 8:<3} "
            f"text_length≈{len(token):<3}"
        )


# ============================================================
# 47. SECRET ROTATION
# ============================================================

def rotation_demo() -> None:
    section("47 🔄 Secret Rotation Pattern")

    old_secret = secrets.token_urlsafe(32)
    new_secret = secrets.token_urlsafe(32)

    show("old secret", mask(old_secret, 6))
    show("new secret", mask(new_secret, 6))
    show(
        "same?",
        secrets.compare_digest(
            old_secret,
            new_secret,
        ),
    )

    print(
        """
Production rotation commonly means:
    create new secret
    ↓
deploy/support overlap when required
    ↓
migrate clients
    ↓
revoke old secret
    ↓
audit usage
"""
    )


# ============================================================
# 48. ENVIRONMENT VARIABLE PRINCIPLE
# ============================================================

def environment_demo() -> None:
    section("48 🌱 Environment / Secret Management")

    print(
        """
Demo principle:

✅ Keep secrets outside source code.
✅ Prefer a dedicated secret manager or protected environment/config system.
✅ Restrict access using least privilege.
✅ Rotate secrets.
✅ Never commit real credentials to Git.
✅ Avoid logging raw tokens.
✅ Separate development/test/prod credentials.
"""
    )


# ============================================================
# 49. SECRET STORAGE WARNING
# ============================================================

def storage_warning_demo() -> None:
    section("49 🗄️ Secret Storage Warning")

    print(
        """
Not every secret should be stored the same way.

Passwords:
    use a password-hashing / password-KDF solution.

API tokens:
    often store a digest or otherwise protected representation.

Encryption keys:
    typically belong in a key-management / secret-management system.

Session tokens:
    design storage and revocation around the session architecture.

The correct storage mechanism depends on what the value is used for.
"""
    )


# ============================================================
# 50. PASSWORD VS TOKEN
# ============================================================

def password_vs_token_demo() -> None:
    section("50 🔑 Password vs Token")

    print(
        """
PASSWORD
--------
User chooses it.
Low entropy may occur.
Needs password-specific hashing/KDF.
Should not be generated casually with a simple random string and treated as equivalent.

TOKEN
-----
Server can generate it.
Can use high-entropy cryptographic randomness.
Often short-lived and/or single-use.
Can be stored as a digest depending on the design.
"""
    )


# ============================================================
# 51. BASE64 / HEX TRADEOFF
# ============================================================

def encoding_tradeoff_demo() -> None:
    section("51 🔤 Hex vs URL-Safe Encoding")

    raw = secrets.token_bytes(16)

    hex_value = raw.hex()

    url_value = base64.urlsafe_b64encode(
        raw
    ).decode("ascii").rstrip("=")

    show("raw bytes", len(raw))
    show("hex chars", len(hex_value))
    show("URL-safe chars", len(url_value))

    print(
        """
Hex:
    very simple
    easy to inspect
    longer representation

URL-safe Base64:
    more compact text
    convenient in URLs
"""
    )


# ============================================================
# 52. MASKING
# ============================================================

def masking_demo() -> None:
    section("52 🙈 Secret Masking")

    secret = secrets.token_urlsafe(32)

    show("raw length", len(secret))
    show("masked", mask(secret, 5))

    print(
        "\n📌 Masking helps demonstrations/logging, but it is not a substitute for access control."
    )


# ============================================================
# 53. AUTH HEADER EXAMPLE
# ============================================================

def auth_header_demo() -> None:
    section("53 🌐 Authorization Header Pattern")

    token = secrets.token_urlsafe(32)

    header = f"Bearer {token}"

    show(
        "header",
        "Bearer " + mask(token, 6),
    )

    print(
        "\n⚠️ Do not expose raw bearer tokens in logs, exceptions, screenshots, or telemetry."
    )


# ============================================================
# 54. WEBHOOK SECRET
# ============================================================

def webhook_secret_demo() -> None:
    section("54 🔔 Webhook Secret")

    webhook_secret = secrets.token_urlsafe(32)

    payload = b'{"event":"created"}'

    signature = hmac.new(
        webhook_secret.encode(),
        payload,
        hashlib.sha256,
    ).hexdigest()

    show("webhook secret", mask(webhook_secret, 6))
    show("signature", mask(signature, 8))


# ============================================================
# 55. API KEY PREFIX + DIGEST
# ============================================================

def api_key_storage_demo() -> None:
    section("55 🗃️ API Key Storage Pattern")

    raw_key = secrets.token_urlsafe(32)
    public_prefix = "ak_live_"

    full_key = (
        public_prefix
        + raw_key
    )

    digest = hashlib.sha256(
        full_key.encode("utf-8")
    ).hexdigest()

    show("presented key", mask(full_key, 8))
    show("stored digest", mask(digest, 8))

    print(
        """
The server can identify the key record using a safe prefix/id
and verify the presented secret against stored protected material.
Exact database design varies by system.
"""
    )


# ============================================================
# 56. PRODUCTION TOKEN FLOW
# ============================================================

def production_flow_demo() -> None:
    section("56 🚀 Production Token Flow")

    print(
        """
REQUEST
  ↓
secrets.token_urlsafe(32)
  ↓
high-entropy random token
  ↓
store protected representation
  ↓
send raw token over HTTPS
  ↓
client presents token
  ↓
lookup / compare
  ↓
check expiry / scope / revocation / purpose
  ↓
accept or reject
"""
    )


# ============================================================
# 57. SECURITY CHECKLIST
# ============================================================

def security_checklist_demo() -> None:
    section("57 ✅ Security Checklist")

    checks = [
        "Use secrets for security-sensitive random values.",
        "Use enough entropy for the threat model.",
        "Do not use timestamps as secret tokens.",
        "Do not use predictable seeds.",
        "Do not use random.py for authentication secrets.",
        "Do not log raw secrets.",
        "Use HTTPS for secret transmission.",
        "Expire short-lived tokens.",
        "Revoke single-use/reset/session tokens when appropriate.",
        "Store passwords with password-specific hashing/KDF.",
        "Consider digest storage for bearer-style tokens.",
        "Rotate long-lived secrets.",
        "Apply least-privilege access controls.",
    ]

    for index, check in enumerate(
        checks,
        start=1,
    ):
        print(
            f"{index:>2}. {check}"
        )


# ============================================================
# 58. OUTPUT PREDICTION
# ============================================================

def prediction_demo() -> None:
    section("58 🎯 Output Prediction")

    print(
        """
Q1:
secrets.randbelow(10)
→ integer in [0, 9]

Q2:
len(secrets.token_bytes(32))
→ 32

Q3:
len(secrets.token_hex(16))
→ 32

Q4:
secrets.compare_digest("abc", "abc")
→ True

Q5:
secrets.compare_digest("abc", "abd")
→ False

Q6:
secrets.token_urlsafe(...)
→ URL-safe text containing cryptographically random data

Q7:
Should secrets.token_urlsafe(32) be used instead of a timestamp
as a password reset token?
→ Yes

Q8:
Should random.random() be the default choice for session tokens?
→ No

Q9:
Does masking a token make the token itself secure?
→ No

Q10:
Does uniqueness automatically imply unpredictability?
→ No
"""
    )


# ============================================================
# 59. COMMON MISTAKES
# ============================================================

def common_mistakes_demo() -> None:
    section("59 🚨 Common Mistakes")

    print(
        """
❌ random.random() for password-reset tokens
✅ secrets.token_urlsafe()

❌ Timestamp-based session token
✅ cryptographically random token

❌ username + timestamp as API key
✅ high-entropy random value

❌ Logging raw bearer tokens
✅ redact/mask and restrict sensitive telemetry

❌ Storing passwords with plain SHA-256
✅ use a password-specific hashing/KDF strategy

❌ Reusing one token forever
✅ apply expiration and rotation/revocation as appropriate

❌ Assuming "unique" means "secure"
✅ secure tokens need unpredictability / entropy
"""
    )


# ============================================================
# 60. MASTER MENTAL MODEL
# ============================================================

def mastery_summary() -> None:
    section("60 🏆 secrets Master Mental Model")

    print(
        """
                    🔐 secrets
                         │
          ┌──────────────┼───────────────┐
          │              │               │
      🎲 Random       🔢 Encoding      🛡️ Compare
          │              │               │
    ┌─────┼─────┐   ┌────┼────┐      compare_digest
    │     │     │   │    │    │
 bytes  hex  urlsafe Base64 text
    │     │     │
    │     │     ├── session token
    │     │     ├── reset token
    │     │     ├── API token
    │     │     └── invite token
    │
    ├── randbelow()
    ├── randbits()
    └── choice()

Golden Rule:
    security-sensitive randomness → secrets
    general-purpose pseudo-randomness → random
"""
    )


# ============================================================
# 🚀 MAIN
# ============================================================

def main() -> None:
    basics_demo()
    token_bytes_demo()
    token_hex_demo()
    token_urlsafe_demo()
    randbelow_demo()
    randbelow_edge_demo()
    randbits_demo()
    choice_demo()
    password_demo()
    structured_password_demo()
    otp_demo()
    alphanumeric_demo()
    session_token_demo()
    reset_token_demo()
    api_key_demo()
    invitation_demo()
    compare_digest_demo()
    bytes_compare_demo()
    token_hash_demo()
    hmac_signature_demo()
    secure_shuffle_demo()
    secure_draw_demo()
    unique_numbers_demo()
    encoding_pipeline_demo()
    entropy_demo()
    token_length_demo()
    secure_vs_pseudo_demo()
    session_dataclass_demo()
    one_time_token_demo()
    validation_demo()
    api_token_validation_demo()
    reset_link_demo()
    invite_link_demo()
    magic_login_demo()
    reset_record_demo()
    random_identifier_demo()
    nonce_demo()
    csrf_demo()
    cookie_demo()
    secret_from_bytes_demo()
    reproducibility_demo()
    timestamp_mistake_demo()
    predictable_secret_demo()
    equality_demo()
    uniqueness_demo()
    token_size_demo()
    rotation_demo()
    environment_demo()
    storage_warning_demo()
    password_vs_token_demo()
    encoding_tradeoff_demo()
    masking_demo()
    auth_header_demo()
    webhook_secret_demo()
    api_key_storage_demo()
    production_flow_demo()
    security_checklist_demo()
    prediction_demo()
    common_mistakes_demo()
    mastery_summary()


if __name__ == "__main__":
    main()
