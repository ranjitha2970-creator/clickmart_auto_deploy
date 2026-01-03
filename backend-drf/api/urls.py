from django.urls import path
from users import views as UserViews
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from products import views as ProductViews
from carts import  views as CartViews
from orders import views as OrderView


urlpatterns = [

    #USER APIs
    path('register/', UserViews.RegisterView.as_view()),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', UserViews.ProfileView.as_view()),

    #Product APIs
    #Product List
    path('products/',ProductViews.ProductListView.as_view()),

    #Product detail
    path('products/<int:pk>/', ProductViews.ProductDetailView.as_view()),

    #Cart API
    path('cart/', CartViews.CartView.as_view()),

    #Manage Cart
    path('cart/items/<int:item_id>/', CartViews.ManageCartItemView.as_view()),





    #Add to cart
    path('cart/add/', CartViews.AddToCartView.as_view()),

    #orders
    path('orders/place/', OrderView.PlaceOrderView.as_view()),

    path('orders/', OrderView.MyOrdersView.as_view()),

    path('orders/<int:pk>/', OrderView.OrderDetailView.as_view()),

]

