from django.contrib import admin
from restapi.models import (
    Department,
    BdLine,
    BdMachine,
    SparePart,
    SubEquipment,
    BreakdownSlip
)
from django.contrib.auth.models import Group
from restapi.forms import BdslipAdminForm
# Register your models here.


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    """Admin view for Department."""

    list_display = ("name", )
    list_per_page = 10


@admin.register(BdLine)
class BdLineAdmin(admin.ModelAdmin):
    """Admin view for BdLine."""

    list_display = ("name", )
    list_per_page = 10


@admin.register(BdMachine)
class BdMachineAdmin(admin.ModelAdmin):
    """Admin view for BdMachine."""

    list_display = ("name", "line_id")
    list_per_page = 10


@admin.register(SparePart)
class SparePartAdmin(admin.ModelAdmin):
    """Admin view for SparePart."""

    list_display = ("item_code", "name", 'cost')
    list_per_page = 10


@admin.register(SubEquipment)
class SubEquipmentAdmin(admin.ModelAdmin):
    """Admin view for SubEquipment."""

    list_display = ("name", "machine_id", "parent_id")
    list_per_page = 10


@admin.register(BreakdownSlip)
class BreakdownSlipAdmin(admin.ModelAdmin):
    """Admin view for BreakdownSlip."""

    list_display = (
        'slip_number', 'line_name', 'machine_name', 'shift', 'total_time',
        'operator_name', 'maintenance_name', 'operator_dept', 'maintenance_dept',)
    list_per_page = 10
    add_form_template = 'bdslip_admin/includes/bdslip_form_admin.html'
    def get_form(self, request, obj=None, change=None, **kwargs):
        if not obj:
            # Use a different form only when adding a new record
            return BdslipAdminForm
        return super().get_form(request, obj=obj, change=change, **kwargs)


admin.site.unregister(Group)
admin.site.site_header = "Breakdown Slip"
admin.site.site_title = "Admin Panel"
admin.site.index_title = "Breakdown Slip"
