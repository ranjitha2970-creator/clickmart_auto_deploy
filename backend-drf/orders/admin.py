from django.contrib import admin


from .models import Order,OrderItem

class OrderItemline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['order','product','quantity','price','total_price']

class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemline]

# Register your models here.

admin.site.register(Order,OrderAdmin)
#admin.site.register((OrderItem))
