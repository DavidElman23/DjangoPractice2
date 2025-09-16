from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='movies.index'),
    path('<int:id>/', views.show, name='movies.show'),
    path('<int:id>/review/create/', views.create_review, name='movies.create_review'),
    path('<int:id>/review/<int:review_id>/edit/', views.edit_review, name='movies.edit_review'),
    path('<int:id>/review/<int:review_id>/delete/', views.delete_review, name='movies.delete_review'),
    path('reviews/top/', views.top_reviews, name='movies.top_reviews'),
    path('reviews/<int:review_id>/<str:direction>/', views.vote_review, name='movies.vote_review'),
    path('my-reviews/', views.my_reviews, name='movies.my_reviews'),

]