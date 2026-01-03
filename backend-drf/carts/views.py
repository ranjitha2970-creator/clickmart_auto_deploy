from django.core.serializers import serialize
from django.shortcuts import render,get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from products.models import Product
from rest_framework import status
from .models import Cart,CartItem
from .serializers import CartSerializer,CartItemSerializer
from rest_framework import status




# Create your views here.
class CartView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        #get or create the cart for logged in user
        cart,created = Cart.objects.get_or_create(user=request.user)
        serializer=CartSerializer(cart)
        return Response(serializer.data)

class AddToCartView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):
        #take the input
        product_id=request.data.get('product_id')
        quantity=request.data.get('quantity')


        if not product_id:
            return Response({'error':'product id is required'})

        #get the product
        product = get_object_or_404(Product,id=product_id,is_active=True) #product should be true

        #get or create the cart
        cart, _ = Cart.objects.get_or_create(user=request.user)

        #get or create cart item
        item, created = CartItem.objects.get_or_create(cart=cart, product=product)

        if not created: #cart item already exist
            #5
            #5+
            #item.qunatity = item.qunatity + qunatity
            item.quantity += int(quantity)
            item.save()
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ManageCartItemView(APIView):
    permission_classes = [IsAuthenticated]
    def patch(self,request,item_id):
        if not 'change' in request.data:
            return Response({"error":"Provide 'change' field"})

        change=int(request.data.get('change')) # change can be +1 or -1

        item = get_object_or_404(CartItem,pk=item_id, cart__user= request.user)
        product=item.product

        #for adding, check the stock
        if change > 0: #change =1
            if item.quantity + change > product.stock:
                return Response({'error':'Not enough stock'})

        new_qty=item.quantity + change
        #change can be +1 or -1
        """
        item_quantity=2
        new_qty = item_quantity+change
        new_qty=2+1
        3
        new_qty=2-1
        1
        """
        if new_qty <=0:
            #remove item from cart
            item.delete()
            return Response({"success":"Item removed"})

        #Save the quantity
        item.quantity = new_qty
        item.save()
        serializer =CartItemSerializer(item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self,request,item_id):
        item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)













































