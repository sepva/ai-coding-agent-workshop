from app.net.defaults import *  # noqa: F401,F403
from app.net import defaults

# Production retries more aggressively than the defaults.
MAX_RETRIES = defaults.MAX_RETRIES * 2 + 1
