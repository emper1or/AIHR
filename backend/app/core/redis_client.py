"""Redis client configuration."""
import redis
from rq import Queue

from app.core.config import settings

# Redis connection
redis_client = redis.from_url(settings.REDIS_URL)

# RQ Queue
task_queue = Queue("default", connection=redis_client)

