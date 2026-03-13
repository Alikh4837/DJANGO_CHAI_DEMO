from django.contrib import admin
from .models import chaivariety, ChaiREview, Store, ChaiCertificiate

# Register your models here.
class ChaiREviewInline(admin.TabularInline):
    model=ChaiREview
    extra=2

class chaivarietyAdmin(admin.ModelAdmin):
    inlines=[ChaiREviewInline]
    list_display=('name','type','date_added')
    inlines=[ChaiREviewInline]

class storeAdmin(admin.ModelAdmin):
    list_display=('name','location')
    filter_horizontal=('chaivarities',)

class chaiCertificateAdmin(admin.ModelAdmin):
    list_display=('chai','certificate_number','issue_date','expiry_date')

admin.site.register(chaivariety,chaivarietyAdmin)
admin.site.register(Store,storeAdmin)
admin.site.register(ChaiCertificiate,chaiCertificateAdmin)