from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Message
from django.db.models import Q
from django.http import JsonResponse  
from django.contrib.auth import get_user_model

# Create your views here.
def chat_room(request, room_name):
  search_query = request.GET.get('search', '')
  users = User.objects.filter(username__icontains=search_query)
  chats = Message.objects.filter(Q(sender=request.user) & Q(receiver__username=room_name) | (Q(receiver=request.user) & Q(sender__username=room_name)))
  
  #filter the messages containing the search query
  if search_query:
    chat = chats.filter(Q(content__icontains=search_query))
    
  #order the messages by timestamp
  chats = chats.order_by('timestamp')
  user_last_message = []
  
  for user in users:
    last_message = chats.filter((Q(sender=request.user) & Q(receiver=user)) | (Q(receiver=request.user) & Q(sender=user))).order_by('-timestamp').first()
    user_last_message.append({
      'user': user,
      'last_message': last_message
    })
    
  return render(request, 'chat.html', {
    'room_name': room_name,
    'users': users,
    'chats': chats,
    'user_last_message': user_last_message,
    'search_query': search_query
  })

