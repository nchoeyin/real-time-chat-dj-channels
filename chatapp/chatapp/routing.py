"""
WebSocket routing configuration for the chat application.
"""

from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    # WebSocket URL pattern for chat room
    # This will match URLs like /ws/chat/room_name/
    re_path(r'ws/chat/(?P<room_name>\w+)/$', consumers.ChatConsumer.as_asgi()),
]
