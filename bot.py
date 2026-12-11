import os
from datetime import datetime, timedelta, timezone

from mastodon import Mastodon

# 04:00 and 17:00 UTC together land on Thursday in every timezone.
POST_HOURS_UTC = [4, 17]

mastodon = Mastodon(
    access_token=os.environ["SECRET_KEY"],
    api_base_url="https://mastodon.social/",
)

now = datetime.now(timezone.utc)
today = now.replace(hour=0, minute=0, second=0, microsecond=0)
thursday = today + timedelta(days=(3 - today.weekday()) % 7)

for hour in POST_HOURS_UTC:
    slot = thursday + timedelta(hours=hour)
    # Mastodon requires scheduled posts to be at least 5 minutes out.
    if slot < now + timedelta(minutes=10):
        continue
    media = mastodon.media_post("media/thursday.jpg", description="Nadia from the Russian Doll fearing that she would never see a Thursday again says, \"Thursday. What a concept\" while smoking a cigarette", synchronous=True)
    mastodon.status_post("Thursday. What a concept.", media_ids=[media], scheduled_at=slot)
    print(f"Scheduled for {slot}")
