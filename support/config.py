import os

BASE_URL = os.environ.get("TOOLSHOP_BASE_URL", "https://practicesoftwaretesting.com")
API_BASE_URL = os.environ.get("TOOLSHOP_API_BASE_URL", "https://api.practicesoftwaretesting.com")

# Public demo account documented and sanctioned by the application itself for exactly this
# purpose (see TEST_PLAN.md "Approach"). This is example data the app ships, not a secret,
# so it is safe to keep as a default here; override via env vars if needed.
DEMO_EMAIL = os.environ.get("TOOLSHOP_DEMO_EMAIL", "customer@practicesoftwaretesting.com")
DEMO_PASSWORD = os.environ.get("TOOLSHOP_DEMO_PASSWORD", "welcome01")

REQUEST_TIMEOUT = float(os.environ.get("TOOLSHOP_REQUEST_TIMEOUT", "15"))
